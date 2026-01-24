# Qwen3-TTS CLI

A simple command-line tool to generate speech from text using Qwen3-TTS models.

## Quick Start

### 1. Setup

```bash
cd qwen3-tts-cli
chmod +x setup.sh
./setup.sh
```

### 2. Usage

```bash
# Basic usage (outputs to current directory)
./tts "Hello, how are you today?"

# Specify output file
./tts "Hello world" -o greeting.wav

# Specify output directory
./tts "Hello world" -d ~/Desktop

# Specify language
./tts "你好世界" -l Chinese -o chinese.wav

# Voice cloning (provide reference audio and its transcript)
./tts "Clone my voice" --clone reference.wav "This is the reference transcript"
```

## Options

| Option | Description |
|--------|-------------|
| `-o, --output FILE` | Output file path (default: auto-generated with timestamp) |
| `-d, --dir DIR` | Output directory (default: current directory) |
| `-l, --lang LANG` | Language: Auto, English, Chinese, Japanese, Korean, German, French, Russian, Portuguese, Spanish, Italian |
| `-m, --model MODEL` | Model name (default: Qwen/Qwen3-TTS-12Hz-1.7B-Base) |
| `--clone FILE TEXT` | Voice cloning: reference audio file and its transcript |
| `--device DEVICE` | Device: cuda:0, cuda:1, mps, cpu (default: auto-detect) |
| `-h, --help` | Show help message |

## Examples

```bash
# Generate with default voice
./tts "The quick brown fox jumps over the lazy dog."

# Save to specific location
./tts "Important announcement" -o /path/to/announcement.wav

# Generate Chinese speech
./tts "欢迎使用语音合成系统" -l Chinese

# Generate Japanese speech
./tts "こんにちは、世界" -l Japanese -o hello_japanese.wav

# Clone a voice
./tts "This is my cloned voice speaking" \
    --clone my_voice_sample.wav \
    "This is the original transcript of my voice sample"

# Force CPU (for systems without GPU)
./tts "Hello world" --device cpu
```

## Supported Languages

- Auto (auto-detect)
- English
- Chinese
- Japanese
- Korean
- German
- French
- Russian
- Portuguese
- Spanish
- Italian

## Available Models

| Model | Description |
|-------|-------------|
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` | Default model, supports voice cloning |
| `Qwen/Qwen3-TTS-12Hz-0.6B-Base` | Lighter model, lower resource usage |
| `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` | Create voices from text descriptions |
| `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` | 9 preset voices with emotion control |

## System Requirements

- Python 3.10+
- ~8GB RAM (16GB recommended)
- GPU with 8GB+ VRAM (optional, for faster generation)
- macOS (MPS), Linux (CUDA), or Windows (CUDA/CPU)

## First Run

The first run will download the model weights (~3GB). Subsequent runs will use the cached model.

## Add to PATH (Optional)

To use `tts` command from anywhere:

```bash
# Add to your ~/.bashrc or ~/.zshrc
export PATH="$PATH:/Users/ankushsingh/qwen3-tts-cli"

# Then reload
source ~/.bashrc  # or source ~/.zshrc
```

Now you can use:
```bash
tts "Hello from anywhere!"
```

## Troubleshooting

### Out of Memory
Use the smaller model:
```bash
./tts "Hello" -m "Qwen/Qwen3-TTS-12Hz-0.6B-Base"
```

### Slow on CPU
Consider using a GPU or the smaller 0.6B model.

### Model Download Issues
The model is downloaded from Hugging Face. Ensure you have internet access and sufficient disk space.

## License

This tool uses Qwen3-TTS which is released under the Apache 2.0 license.
