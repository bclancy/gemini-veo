#!/usr/bin/env python

import os
import time
from datetime import datetime

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from loguru import logger

def datetag() -> str:
    """Create a date tag 'YYYYMMDD' using current date. 
    Useful for appending to file names for proper sorting."""
    return datetime.now().strftime('%Y%m%d')

def main():
    load_dotenv()

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    
    # prompt for video creation
    try:
        operation = client.models.generate_videos(
            model="veo-3.0-generate-preview",
            prompt="""
              a nerdy IT guy during a rainstorm and flood bailing water over a 3-ft chain link fence,
              The water being bailed needs to be going over the chain link fence and opposite from the side he is on
            """,
            config=types.GenerateVideosConfig(
                negative_prompt="barbwire",
            ),
        )
    except errors.ClientError as e:
        logger.error(f"{e.message}")
        return

    # wait for the video(s) to be generated
    while not operation.done:
        time.sleep(20)
        operation = client.operations.get(operation)

    # download the Gemini veo3 AI created video
    generated_video = operation.result.generated_videos[0]
    client.files.download(file=generated_video.video)

    # save the video locally
    filename = f"veo3_video-{datetag()}.mp4"
    generated_video.video.save(filename)
    logger.info("Video File Downloaded: {filename}")


if __name__ == "__main__":
    main()
