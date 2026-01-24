#!/usr/bin/env python3
"""
Qwen3-TTS CLI - Generate speech from text using Qwen3-TTS models.

Usage:
    python tts_generate.py "Your text here"
    python tts_generate.py "Your text here" --output /path/to/output.wav
    python tts_generate.py "Your text here" --language Chinese
    python tts_generate.py "Your text here" --ref-audio reference.wav --ref-text "Reference transcript"
"""

import argparse
import os
import sys
from pathlib import Path
from datetime import datetime

import torch
import soundfile as sf


def get_device():
    """Detect the best available device."""
    if torch.cuda.is_available():
        return "cuda:0"
    elif torch.backends.mps.is_available():
        return "mps"
    else:
        return "cpu"


def generate_speech(
    text: str,
    output_path: str,
    language: str = "Auto",
    model_name: str = "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
    ref_audio: str = None,
    ref_text: str = None,
    device: str = None,
):
    """
    Generate speech from text using Qwen3-TTS.

    Args:
        text: The text to convert to speech
        output_path: Path to save the output audio file
        language: Language of the text (Auto, English, Chinese, etc.)
        model_name: The Qwen3-TTS model to use
        ref_audio: Path to reference audio for voice cloning (optional)
        ref_text: Transcript of reference audio (optional)
        device: Device to run on (cuda:0, mps, cpu)
    """
    from qwen_tts import Qwen3TTSModel

    if device is None:
        device = get_device()

    print(f"Loading model: {model_name}")
    print(f"Using device: {device}")

    # Determine dtype based on device
    if device == "cpu":
        dtype = torch.float32
        attn_impl = "sdpa"
    elif device == "mps":
        dtype = torch.float32
        attn_impl = "sdpa"
    else:
        dtype = torch.bfloat16
        attn_impl = "flash_attention_2"

    # Try flash attention, fall back to sdpa if not available
    try:
        model = Qwen3TTSModel.from_pretrained(
            model_name,
            device_map=device,
            dtype=dtype,
            attn_implementation=attn_impl,
        )
    except Exception as e:
        print(f"Flash attention not available, using SDPA: {e}")
        model = Qwen3TTSModel.from_pretrained(
            model_name,
            device_map=device,
            dtype=dtype,
            attn_implementation="sdpa",
        )

    print(f"Generating speech for: '{text[:50]}{'...' if len(text) > 50 else ''}'")

    # Voice cloning mode
    if ref_audio and ref_text:
        print(f"Using voice cloning with reference: {ref_audio}")
        wavs, sr = model.generate_voice_clone(
            text=text,
            language=language,
            ref_audio=ref_audio,
            ref_text=ref_text,
        )
    # Default generation (uses model's default voice)
    else:
        # For Base model without reference, we need to provide a default reference
        # Using a simple approach - the model expects voice cloning input
        print("Generating with default voice...")
        # Use a sample reference from the model's examples
        default_ref_audio = "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/clone.wav"
        default_ref_text = "Okay. Yeah. I resent you. I love you. I respect you. But you know what? You blew it!"

        wavs, sr = model.generate_voice_clone(
            text=text,
            language=language,
            ref_audio=default_ref_audio,
            ref_text=default_ref_text,
        )

    # Ensure output directory exists
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # Save the audio
    sf.write(output_path, wavs[0], sr)
    print(f"Audio saved to: {output_path}")

    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Generate speech from text using Qwen3-TTS",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "Hello, world!"
  %(prog)s "Hello, world!" -o output.wav
  %(prog)s "Hello, world!" -o /path/to/output.wav
  %(prog)s "你好，世界！" -l Chinese
  %(prog)s "Hello" --ref-audio voice.wav --ref-text "Reference transcript"

Supported Languages:
  Auto, English, Chinese, Japanese, Korean, German, French,
  Russian, Portuguese, Spanish, Italian
        """
    )

    parser.add_argument(
        "text",
        type=str,
        help="The text to convert to speech"
    )

    parser.add_argument(
        "-o", "--output",
        type=str,
        default=None,
        help="Output file path (default: ./tts_output_<timestamp>.wav)"
    )

    parser.add_argument(
        "-d", "--output-dir",
        type=str,
        default=".",
        help="Output directory (default: current directory)"
    )

    parser.add_argument(
        "-l", "--language",
        type=str,
        default="Auto",
        choices=["Auto", "English", "Chinese", "Japanese", "Korean",
                 "German", "French", "Russian", "Portuguese", "Spanish", "Italian"],
        help="Language of the text (default: Auto)"
    )

    parser.add_argument(
        "-m", "--model",
        type=str,
        default="Qwen/Qwen3-TTS-12Hz-1.7B-Base",
        help="Model to use (default: Qwen/Qwen3-TTS-12Hz-1.7B-Base)"
    )

    parser.add_argument(
        "--ref-audio",
        type=str,
        default=None,
        help="Path to reference audio for voice cloning"
    )

    parser.add_argument(
        "--ref-text",
        type=str,
        default=None,
        help="Transcript of the reference audio"
    )

    parser.add_argument(
        "--device",
        type=str,
        default=None,
        choices=["cuda:0", "cuda:1", "mps", "cpu"],
        help="Device to use (default: auto-detect)"
    )

    args = parser.parse_args()

    # Determine output path
    if args.output:
        output_path = args.output
        # If output is just a filename, prepend output_dir
        if not os.path.dirname(output_path):
            output_path = os.path.join(args.output_dir, output_path)
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(args.output_dir, f"tts_output_{timestamp}.wav")

    # Validate voice cloning args
    if (args.ref_audio and not args.ref_text) or (args.ref_text and not args.ref_audio):
        parser.error("Both --ref-audio and --ref-text must be provided together")

    try:
        generate_speech(
            text=args.text,
            output_path=output_path,
            language=args.language,
            model_name=args.model,
            ref_audio=args.ref_audio,
            ref_text=args.ref_text,
            device=args.device,
        )
    except KeyboardInterrupt:
        print("\nGeneration cancelled.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
