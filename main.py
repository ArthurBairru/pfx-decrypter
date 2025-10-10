import os
import csv
from datetime import datetime
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.serialization import pkcs12

def extract_passwords_from_file(password_file):
    """Extract passwords from a .txt file separated by commas"""
    try:
        with open(password_file, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            passwords = [pwd.strip() for pwd in content.split(',') if pwd.strip()]
        return passwords
    except Exception as e:
        print(f"❌ Error reading password file: {e}")
        return []

def decrypt_pfx_file(pfx_path, password):
    """Try to decrypt a PFX file with given password"""
    try:
        with open(pfx_path, 'rb') as f:
            pfx_data = f.read()
        
        # Try to load the PKCS12 file
        private_key, certificate, additional_certs = pkcs12.load_key_and_certificates(
            pfx_data, 
            password.encode('utf-8'), 
            default_backend()
        )
        
        return private_key, certificate, additional_certs
    except Exception as e:
        return None, None, None

def save_certificate_to_cer(certificate, output_path):
    """Save certificate to .cer file in PEM format"""
    try:
        with open(output_path, 'wb') as f:
            f.write(certificate.public_bytes(serialization.Encoding.PEM))
        return True
    except Exception as e:
        print(f"❌ Error saving certificate: {e}")
        return False

def process_pfx_files():
    """Main function to process PFX files with password list"""
    # Configuration
    PASSWORD_FILE = "passwords.txt"
    PRIVATE_FOLDER = "private"
    PUBLIC_FOLDER = "public"
    
    # Create public folder if it doesn't exist
    os.makedirs(PUBLIC_FOLDER, exist_ok=True)
    
    # Extract passwords
    passwords = extract_passwords_from_file(PASSWORD_FILE)
    if not passwords:
        print("❌ No passwords found or error reading password file")
        return []
    
    print(f"🔑 Found {len(passwords)} passwords to test")
    
    # Get list of PFX files
    if not os.path.exists(PRIVATE_FOLDER):
        print(f"❌ Folder '{PRIVATE_FOLDER}' not found")
        return []
    
    pfx_files = [f for f in os.listdir(PRIVATE_FOLDER) if f.lower().endswith('.pfx')]
    if not pfx_files:
        print(f"❌ No .pfx files found in '{PRIVATE_FOLDER}' folder")
        return []
    
    print(f"📁 Found {len(pfx_files)} .pfx files to process")
    
    successful_decryptions = []
    
    # Process each PFX file
    for pfx_file in pfx_files:
        pfx_path = os.path.join(PRIVATE_FOLDER, pfx_file)
        print(f"\n🔐 Processing: {pfx_file}")
        
        success = False
        for password in passwords:
            print(f"   Testing password: {password}")
            private_key, certificate, additional_certs = decrypt_pfx_file(pfx_path, password)
            
            if certificate is not None:
                print(f"   ✅ Success! Password matched: {password}")
                
                # Generate output filename
                base_name = os.path.splitext(pfx_file)[0]
                cer_output_path = os.path.join(PUBLIC_FOLDER, f"{base_name}.cer")
                
                # Save certificate
                if save_certificate_to_cer(certificate, cer_output_path):
                    print(f"   💾 Certificate saved: {cer_output_path}")
                    
                    # Store successful decryption info
                    successful_decryptions.append({
                        "pfx_file": pfx_file,
                        "cer_file": f"{base_name}.cer",
                        "certificate": certificate,
                        "subject": certificate.subject.rfc4514_string(),
                        "issuer": certificate.issuer.rfc4514_string(),
                        "not_valid_before": certificate.not_valid_before,
                        "not_valid_after": certificate.not_valid_after,
                        "serial_number": certificate.serial_number
                    })
                    success = True
                    break
                else:
                    print(f"   ❌ Failed to save certificate for {pfx_file}")
        
        if not success:
            print(f"   ❌ Failed to decrypt {pfx_file} with any password")
    
    return successful_decryptions

def generate_certificate_report(certificates_info):
    """Generate CSV report from certificate information"""
    CERT_FOLDER = "./public"
    OUTPUT_FILE = "certificates_report.csv"
    
    # Prepare CSV header (removed "Senha" field)
    fields = ["Arquivo", "Emitido Para", "Emitido Por", "Emitido Em", "Vence Em", "Protocolo (Serial)", "PFX Original"]
    
    # Collect all certificate info
    rows = []
    for cert_info in certificates_info:
        try:
            rows.append({
                "Arquivo": cert_info["cer_file"],
                "Emitido Para": cert_info["subject"],
                "Emitido Por": cert_info["issuer"],
                "Emitido Em": cert_info["not_valid_before"].strftime("%d/%m/%Y %H:%M:%S"),
                "Vence Em": cert_info["not_valid_after"].strftime("%d/%m/%Y %H:%M:%S"),
                "Protocolo (Serial)": str(cert_info["serial_number"]),
                "PFX Original": cert_info["pfx_file"]
            })
        except Exception as e:
            print(f"❌ Error processing certificate info for {cert_info['cer_file']}: {e}")
    
    # Also process existing certificate files in the public folder
    for filename in os.listdir(CERT_FOLDER):
        if filename.lower().endswith((".cer", ".crt", ".pem", ".der")):
            # Skip if already processed
            if any(filename == cert_info["cer_file"] for cert_info in certificates_info):
                continue
                
            path = os.path.join(CERT_FOLDER, filename)
            try:
                cert = load_certificate(path)
                rows.append({
                    "Arquivo": filename,
                    "Emitido Para": cert.subject.rfc4514_string(),
                    "Emitido Por": cert.issuer.rfc4514_string(),
                    "Emitido Em": cert.not_valid_before.strftime("%d/%m/%Y %H:%M:%S"),
                    "Vence Em": cert.not_valid_after.strftime("%d/%m/%Y %H:%M:%S"),
                    "Protocolo (Serial)": str(cert.serial_number),
                    "PFX Original": "N/A"
                })
            except Exception as e:
                print(f"❌ Error reading {filename}: {e}")

    # Write to CSV
    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fields, delimiter=";")
        writer.writeheader()
        writer.writerows(rows)

    print(f"✅ Relatório gerado: {OUTPUT_FILE}")
    print(f"Certificados processados: {len(rows)}")

def load_certificate(path):
    """Load PEM or DER certificate"""
    with open(path, "rb") as f:
        data = f.read()

    try:
        return x509.load_pem_x509_certificate(data, default_backend())
    except Exception:
        return x509.load_der_x509_certificate(data, default_backend())

def main():
    """Main execution function"""
    print("🚀 Starting PFX decryption and certificate extraction...")
    
    # Process PFX files and get successful decryptions
    successful_certs = process_pfx_files()
    
    if successful_certs:
        print(f"\n🎉 Successfully decrypted {len(successful_certs)} PFX files")
        
        # Generate certificate report
        print("\n📊 Generating certificate report...")
        generate_certificate_report(successful_certs)
    else:
        print("\n❌ No PFX files were successfully decrypted")
        
        # Still try to generate report from existing certificates
        print("📊 Generating report from existing certificates...")
        generate_certificate_report([])

if __name__ == "__main__":
    main()