"""Uploaded content packages, as the content modules receive them."""

from fastapi import HTTPException, UploadFile, status


def package_filename(file: UploadFile) -> str:
    """The client-side file name of an uploaded package, which the variant
    keeps so authors can tell which file they loaded; 400 when the upload
    carries none."""
    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded package has no file name",
        )
    return file.filename
