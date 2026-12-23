# File Extensions
# Output the media type based on file extension

def main():
    filename = input("File name: ").strip().lower()
    if "." in filename:
        ext = filename.rsplit(".", 1)[1]
        mime_types = {
            "gif": "image/gif",
            "jpg": "image/jpeg",
            "jpeg": "image/jpeg",
            "png": "image/png",
            "pdf": "application/pdf",
            "txt": "text/plain",
            "zip": "application/zip",
        }
        print(mime_types.get(ext, "application/octet-stream"))
    else:
        print("application/octet-stream")


if __name__ == "__main__":
    main()
