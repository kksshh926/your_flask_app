def allowed_pdf_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in {"pdf"}


def allowed_image_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in {"png", "jpg", "jpeg", "gif"}