"""AWS Lambda handler for pdf-form-builder API."""

from mangum import Mangum

from pdf_form_builder.api.app import app

# Lambda handler
handler = Mangum(app)
