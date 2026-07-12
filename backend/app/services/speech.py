def transcribe_audio(audio_path: str) -> str | None:
    try:
        import torch
        from transformers import WhisperProcessor, WhisperForConditionalGeneration
        import librosa
    except ImportError:
        print("[Speech] transformers/torch/librosa not available")
        return None

    model_id = "openai/whisper-tiny"
    processor = WhisperProcessor.from_pretrained(model_id)
    model = WhisperForConditionalGeneration.from_pretrained(model_id)

    audio_array, sampling_rate = librosa.load(audio_path, sr=16000)

    input_features = processor(
        audio_array,
        sampling_rate=sampling_rate,
        return_tensors="pt",
    ).input_features

    with torch.no_grad():
        predicted_ids = model.generate(input_features)

    transcription = processor.batch_decode(predicted_ids, skip_special_tokens=True)
    print(f"Transcription: {transcription[0]}")

    return transcription[0]


def synthesize_speech(text: str) -> bytes | None:
    try:
        from gtts import gTTS
        import io
        fp = io.BytesIO()
        tts = gTTS(text=text, lang="en")
        tts.write_to_fp(fp)
        fp.seek(0)
        return fp.read()
    except ImportError:
        print("[Speech] gTTS not available, install with: pip install gtts")
        return None
    except Exception as e:
        print(f"[Speech] TTS error: {e}")
        return None
