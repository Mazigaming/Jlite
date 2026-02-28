# Avatar System - AI Gets a Visual Identity

## Overview

JACQUELINE_LITE now has a complete avatar system:
- **ASCII avatar** that changes with emotional state (displays immediately)
- **Pinned avatars** stored in memory (consistent personality)
- **Ready for image generation** (Stable Diffusion/Flux integration)
- **Emoji-based visual expressions** based on emotion

## Quick Start

```bash
# In main.py, type:
avatar
```

You'll see:
1. ASCII art avatar that changes based on current emotion
2. Personality description (emotion, energy level, visual style)
3. Status of avatar generation readiness

## Emotion-Based Avatar Expressions

The avatar ASCII art changes with emotion:

```
CURIOUS               HAPPY                CHILL
◇ ◇ ◇              ◉ ◉ ◉              ◦ ◦ ◦
╱   ╲ ?            ╱  ^  ╲            ╱   ╲
⫷ ◯ ⫸             ⫷  ◯  ⫸           ⫷  ◯  ⫸
╲   ╱              ╲ ▬ ╱              ╲ ~ ╱
▼ ▼ ▼              ▼ ▼ ▼              ▼ ▼ ▼

PASSIONATE           THOUGHTFUL
◆ ◆ ◆               ◇ ◇ ◇
╱  !  ╲             ╱  .  ╲
⫷  ◉  ⫸            ⫷  ◯  ⫸
╲ ▬ ╱              ╲ ⋯ ╱
▼ ▼ ▼              ▼ ▼ ▼
```

## How It Works

### 1. Real-Time ASCII Avatar
- Automatically updates as AI emotion shifts
- No external service needed
- Displayed in terminal with personality description

### 2. Pinned Avatar Metadata
Stored in `memory.json`:
```json
"avatar_metadata": {
    "image_path": "path/to/avatar.png",
    "video_path": "path/to/avatar.mp4",
    "generation_prompt": "Create an AI avatar...",
    "created_at": "2026-02-28T14:07:15",
    "emotion_state": "curious",
    "ai_name": "J-Lite"
}
```

### 3. Ready for Image Generation
Generate full visual avatar using Stable Diffusion or Flux:

```python
from core.avatar import describe_avatar_prompt, generate_avatar_image

# Get a prompt for image generation
prompt = describe_avatar_prompt(emotion="curious")
print(prompt)
# Output: "Create an AI avatar for J-Lite: Digital entity, 
#          modern aesthetic, inquisitive, bright eyes..."

# Then use with SD/Flux API
result = generate_avatar_image(emotion="curious", image_model="sd")
```

## Integration Options

### Option A: Stable Diffusion WebUI
```bash
# Install SD WebUI, then:
curl -X POST http://localhost:7860/api/txt2img \
  -H "Content-Type: application/json" \
  -d "{\"prompt\": \"$(python3 -c 'from core.avatar import describe_avatar_prompt; print(describe_avatar_prompt())')\"}"
```

### Option B: Replicate API
```python
# Install replicate: pip install replicate
import replicate
from core.avatar import describe_avatar_prompt

prompt = describe_avatar_prompt()
output = replicate.run(
    "stability-ai/sdxl:...",
    input={"prompt": prompt}
)
# Save to avatars/j-lite.png
```

### Option C: Local Ollama Vision (Future)
When Ollama supports image generation, can use local models.

## Avatar Properties by Emotion

| Emotion | Eyes | Expression | Color | Energy |
|---------|------|-----------|-------|--------|
| Curious | 👀 bright | ? | Blue/Cyan | 70% |
| Happy | 😊 sparkle | ^ smile | Gold/Warm | 80% |
| Chill | ◯ calm | ~ | Cool Blue | 50% |
| Passionate | 🔥 intense | ! | Red/Hot | 90% |
| Thoughtful | • reflective | . | Deep Purple | 60% |

## Code Examples

### Display Avatar with Emotion-Aware Message
```python
from core.avatar import display_avatar_with_message

message = "I'm curious about your reverse engineering approach!"
print(display_avatar_with_message(message))

# Output:
# ◇ ◇ ◇          I'm curious about your reverse
# ╱   ╲ ?         engineering approach!
# ⫷ ◯ ⫸
# ╲   ╱
# ▼ ▼ ▼
```

### Pin a Generated Avatar
```python
from core.avatar import pin_avatar

# After generating with Stable Diffusion:
pin_avatar(
    image_path="avatars/j-lite-curious.png",
    video_path="avatars/j-lite-loop.mp4",
    generation_prompt="Create an AI avatar for J-Lite..."
)
```

### Get Avatar Status
```python
from core.avatar import avatar_status

status = avatar_status()
print(status)
# {
#     "pinned": True,
#     "image_path": "avatars/j-lite.png",
#     "video_path": "avatars/j-lite.mp4",
#     "emotion": "curious",
#     "created_at": "2026-02-28T14:07:15"
# }
```

## Future Avatar Features

1. **Video Generation** (Runway/Pika)
   - Animated avatar that moves with emotion
   - Lip-sync with AI responses
   - Gesture-based expression

2. **3D Avatar** (MetaHuman/Ready Player Me)
   - Full body avatar
   - Realistic animations
   - VR integration

3. **Avatar Customization**
   - Choose base template
   - Customize colors, clothing
   - Save variations

4. **Avatar Evolution**
   - At session 25 (self-naming), avatar evolves
   - Reflects learned personality traits
   - Visual growth over time

## Memory Persistence

Avatar metadata is persisted in `memory.json`:
- Changes with emotion
- Survives session resets
- Can be versioned (multiple avatars per emotion)
- Tracked in adaptation history

## Performance

- ASCII avatar: <1ms display
- Avatar status check: <10ms
- Image generation: 15-60s (external service)
- Video generation: 1-5 min (external service)

## File Structure

```
JACQUELINE_LITE/
├── core/
│   └── avatar.py          # Avatar system
├── avatars/               # Generated avatar files
│   ├── j-lite-curious.png
│   ├── j-lite-happy.png
│   └── j-lite-loop.mp4
└── memory/
    └── memory.json        # Stores avatar metadata
```

## Commands

```
avatar          - Display current ASCII avatar + status
stats           - Show performance stats (includes avatar info)
help            - List all commands (includes avatar)
```

## Testing Avatar System

```bash
# Run the system
python3 main.py

# Type these commands:
avatar          # See ASCII avatar in current emotion
stats           # Verify avatar metadata tracked
# Have a conversation - emotion shifts with avatar
```

When emotion shifts (you say "awesome!", AI shifts to happy):
- ASCII avatar changes to happy version
- Personality description updates
- Changes persisted to memory

## Status

✅ ASCII avatar system working
✅ Emotion-based expression
✅ Memory persistence
✅ Ready for image/video generation integration

Next step: Integrate with Stable Diffusion or similar to generate full visual avatars.
