# Qwen3-TTS Voice Generation

Generate speech from text using Qwen3-TTS with voice cloning.

## When to use

Use this skill when the user wants to:
- Generate speech/audio from text
- Clone a voice and generate new speech
- Create TTS audio files
- Add voiceover to videos

## CLI Location

```
/Users/ankushsingh/qwen3-tts-cli/tts
```

## Basic Usage

```bash
# Simple text to speech (uses default Ryan voice)
/Users/ankushsingh/qwen3-tts-cli/tts "Your text here" -o output.wav

# With output directory
/Users/ankushsingh/qwen3-tts-cli/tts "Your text here" -d ~/Desktop -o filename.wav
```

## Voice Cloning (Ankush's Voice)

Use this for generating speech in Ankush's voice:

```bash
/Users/ankushsingh/qwen3-tts-cli/tts "Text to speak" \
    --clone /Users/ankushsingh/qwen3-tts-cli/voices/voice-sample-ankush.m4a \
    "Hello everyone welcome to my channel lets get started" \
    -o output.wav
```

**Important:** The reference text must always be exactly: `Hello everyone welcome to my channel lets get started`

## Available Options

| Option | Description | Example |
|--------|-------------|---------|
| `-o, --output` | Output file path | `-o speech.wav` |
| `-d, --dir` | Output directory | `-d ~/Desktop` |
| `-l, --lang` | Language | `-l Chinese`, `-l Hindi` |
| `-v, --voice` | Built-in voice | `-v Aiden`, `-v Vivian` |
| `-s, --style` | Speaking style | `-s "Very excited"` |
| `--clone` | Voice cloning | `--clone audio.wav "transcript"` |
| `--device` | Device to use | `--device cpu` |

## Available Built-in Voices

- **English:** Ryan (default), Aiden
- **Chinese:** Vivian, Serena, Uncle_Fu, Dylan, Eric
- **Japanese:** Ono_Anna
- **Korean:** Sohee

## Supported Languages

Auto, English, Chinese, Japanese, Korean, German, French, Russian, Portuguese, Spanish, Italian

## Examples

### Generate with Ankush's cloned voice
```bash
/Users/ankushsingh/qwen3-tts-cli/tts "Hello doston, aaj hum seekhenge coding" \
    --clone /Users/ankushsingh/qwen3-tts-cli/voices/voice-sample-ankush.m4a \
    "Hello everyone welcome to my channel lets get started" \
    -o ~/Desktop/hindi-intro.wav
```

### Generate with built-in voice and emotion
```bash
/Users/ankushsingh/qwen3-tts-cli/tts "This is absolutely amazing!" \
    -v Aiden \
    -s "Very excited and enthusiastic" \
    -o ~/Desktop/excited.wav
```

### Generate Chinese speech
```bash
/Users/ankushsingh/qwen3-tts-cli/tts "你好世界" \
    -l Chinese \
    -v Vivian \
    -o ~/Desktop/chinese.wav
```

## Timeout

TTS generation can take 30-60 seconds. Always use a timeout of at least 120000ms (2 minutes) when calling via Bash.

## Output Format

- Output is always `.wav` format
- Sample rate: 24000 Hz
- Mono audio
