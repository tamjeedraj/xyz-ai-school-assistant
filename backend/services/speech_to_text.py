from faster_whisper import WhisperModel


MODEL_SIZE = "small"

model = WhisperModel(
    MODEL_SIZE,
    device="cpu",
    compute_type="int8"
)


def speech_to_text(
    audio_path: str
) -> str:

    segments, info = model.transcribe(
        audio_path,
        beam_size=5
    )

    text_parts = []

    for segment in segments:
        text_parts.append(
            segment.text.strip()
        )

    return " ".join(text_parts).strip()