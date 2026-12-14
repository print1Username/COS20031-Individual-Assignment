import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

_model = None


def _get_model():
	global _model
	if _model is not None:
		return _model

	api_key = os.getenv( 'GEMINI_API_KEY' )
	if not api_key:
		return None

	genai.configure( api_key = api_key )
	_model = genai.GenerativeModel( 'gemini-1.5-flash-latest' )
	return _model


def ask_question( question ):
	model = _get_model()
	if model is None:
		return 'GEMINI_API_KEY is not configured. AI feature is unavailable.'

	answer = model.generate_content( question )

	if answer.parts:
		text = answer.text
		if text:
			return text.replace( '*', '' )
		else:
			return None
	else:
		return None
