# Worked Example: Vulnerable vs. Patched File Upload Handler

**Source:** *Coder with Vibes, Not a Vibe Coder*, Appendix B (The Shield Wall), Chapter 10. Referenced by `before-user-input-code-ships.md`.

## Vulnerable

A vulnerable upload handler trusts the client-supplied filename and extension directly:

```python
filename = request.files['upload'].filename
save(f"/uploads/{filename}")
```

This is vulnerable to two distinct, named weakness classes at once. The filename itself is CWE-22, Improper Limitation of a Pathname to a Restricted Directory, path traversal: a filename like `../../etc/passwd` writes outside the intended directory entirely, because nothing strips or rejects the `../` sequence before it's used to build a real filesystem path. And trusting the claimed content type is CWE-434, Unrestricted Upload of File with Dangerous Type: a file named `photo.jpg` that's actually an executable, or a web shell with a spoofed extension, sails through untouched because nothing ever looks at what the file actually is.

## Patched

The patched version generates its own filename server-side, verifies the file's actual magic bytes against the claimed type, and saves only inside a directory the application controls:

```python
safe_name = f"{uuid4()}{Path(filename).suffix}"
verify_magic_bytes(file, expected_type="image/jpeg")
save(UPLOAD_DIR / safe_name)
```

The fix isn't more validation for its own sake, it's refusing to trust anything the client claims about its own upload. Three separate things changed, and each one closes a specific gap: the filename is generated server-side (closes CWE-22, there's no client-supplied path component left to traverse with), the file's actual binary signature is checked against the claimed type rather than trusting the extension (closes CWE-434), and the save target is a fixed, application-controlled directory rather than a path built from user input. Test this by attempting the exact attack it's meant to stop: upload a file named `../../../tmp/evil.jpg` and confirm it lands inside `UPLOAD_DIR`, not outside it, and upload a renamed executable with a `.jpg` extension and confirm `verify_magic_bytes` actually rejects it rather than passing on the extension alone.
