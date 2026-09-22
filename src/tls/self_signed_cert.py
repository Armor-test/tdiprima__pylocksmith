"""
cryptography.x509: generate a self-signed certificate, serialize to PEM, load and inspect it.

Use for: local dev TLS, internal CAs, tests. In production get certs from an ACME client (Let's Encrypt) or your org's CA.
Note: pyOpenSSL's `crypto` module is deprecated; this is the maintained API it now wraps.
"""

import datetime

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID

# Modern default: P-256 EC key (smaller and faster than RSA-2048)
private_key = ec.generate_private_key(ec.SECP256R1())

subject = issuer = x509.Name(
    [
        x509.NameAttribute(NameOID.COMMON_NAME, "example.secureapp.com"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Secure App Inc"),
    ]
)
now = datetime.datetime.now(datetime.UTC)

cert = (
    x509.CertificateBuilder()
    .subject_name(subject)
    .issuer_name(issuer)
    .public_key(private_key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(now)
    .not_valid_after(now + datetime.timedelta(days=365))
    .add_extension(x509.SubjectAlternativeName([x509.DNSName("example.secureapp.com")]), critical=False)
    .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
    .sign(private_key, hashes.SHA256())
)

cert_pem = cert.public_bytes(serialization.Encoding.PEM)
key_pem = private_key.private_bytes(
    serialization.Encoding.PEM,
    serialization.PrivateFormat.PKCS8,
    serialization.NoEncryption(),  # use BestAvailableEncryption(b"pw") for on-disk keys
)

# Load back and inspect
loaded = x509.load_pem_x509_certificate(cert_pem)
print("Subject CN:", loaded.subject.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value)
print("Issuer:", loaded.issuer.rfc4514_string())
print("SANs:", loaded.extensions.get_extension_for_class(x509.SubjectAlternativeName).value.get_values_for_type(x509.DNSName))
print("Valid until:", loaded.not_valid_after_utc)
print("Fingerprint (SHA-256):", loaded.fingerprint(hashes.SHA256()).hex())
print("Cert PEM preview:\n", cert_pem.decode()[:120], "...")
