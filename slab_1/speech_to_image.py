import requests
import json
from pydub import AudioSegment
from io import BytesIO

# MonsterAPI credentials
API_KEY = 'your_monsterapi_key'
SPEECH_TO_TEXT_URL = 'https://api.monsterapi.ai/speech-to-text'
TEXT_TO_IMAGE_URL = 'https://api.monsterapi.ai/text-to-image'

# Function to convert audio to text
def audio_to_text(audio_file_path):
    # Convert audio to WAV format if it's not already
    audio = AudioSegment.from_file(audio_file_path)
    wav_audio = BytesIO()
    audio.export(wav_audio, format='wav')
    wav_audio.seek(0)

    # Prepare headers and data for the API request
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'audio/wav',
    }

    # Send audio to MonsterAPI for transcription
    response = requests.post(SPEECH_TO_TEXT_URL, headers=headers, files={'file': wav_audio})
    if response.status_code == 200:
        return response.json().get('text', '')
    else:
        print(f"Error transcribing audio: {response.status_code}")
        return None

# Function to generate image from text
def generate_image_from_text(prompt_text):
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json',
    }
    data = {
        'prompt': prompt_text,
        'model': 'stable-diffusion-v1',
        'num_images': 1,
        'size': '512x512',
    }

    # Send request to MonsterAPI to generate image
    response = requests.post(TEXT_TO_IMAGE_URL, headers=headers, json=data)
    if response.status_code == 200:
        image_url = response.json().get('image_url')
        if image_url:
            print(f"Image generated successfully: {image_url}")
        else:
            print("No image URL returned.")
    else:
        print(f"Error generating image: {response.status_code}")

# Main function
def main():
    audio_file_path = 'input_audio.wav'  # Path to your audio file
    print("Converting speech to text...")
    text = audio_to_text(audio_file_path)
    if text:
        print(f"Transcribed Text: {text}")
        print("Generating image from text...")
        generate_image_from_text(text)

if __name__ == '__main__':
    main()
