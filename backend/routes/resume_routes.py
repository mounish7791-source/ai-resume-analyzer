from flask import Blueprint, request, jsonify
from services.parser_service import extract_text_from_pdf
from services.gemini_service import analyze_resume

resume_bp = Blueprint("resume", __name__)

@resume_bp.route("/analyze-resume", methods=["POST"])
def analyze_resume_route():

    try:

        if "resume" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["resume"]

        if file.filename == "":
            return jsonify({"error": "Empty filename"}), 400

        if not file.filename.endswith(".pdf"):
            return jsonify({"error": "Only PDF files allowed"}), 400

        extracted_text = extract_text_from_pdf(file)

        if not extracted_text.strip():
            return jsonify({"error": "No text extracted"}), 400

        result = analyze_resume(extracted_text)

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500