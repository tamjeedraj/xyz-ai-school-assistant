import edge_tts


VOICE = "en-IN-NeerjaNeural"


async def text_to_speech(
    text: str,
    output_path: str
):
    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE
    )

    await communicate.save(
        output_path
    )

    return output_path