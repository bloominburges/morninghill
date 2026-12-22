---
name: audiocapture
description: "Use $audiocapture to record an authorized microphone or stream, or extract a short audio clip from a local file."
---

# Audio capture

Agree on the exact source, start point, maximum duration and private destination. Confirm permission to use the material and consent from everyone being recorded. For a planning request, stop at the plan. Let the user handle device permissions. If access is denied, stop.

## How to use this skill

For an approved local file, run this in a private working folder with FFmpeg and FFprobe installed. This takes 15 seconds from the first audio track starting at 00:30. Adjust the file, track and timing to the request. Use a new filename for each take. Keep `-n` to prevent overwrites.

```sh
test ! -e 'excerpt-001.wav' &&
ffmpeg -nostdin -n -ss 00:00:30 -i 'approved-take.mov' -t 15 \
  -map 0:a:0 -c:a pcm_s16le 'excerpt-001.wav' &&
ffprobe -v error -show_entries stream=codec_name,channels,duration 'excerpt-001.wav'
```

For an approved direct media stream, replace the input with the stream URL and omit `-ss` for live audio. Keep credentials out of commands. Stop at the agreed wall time even if the stream stalls. Use Ctrl+C to request a clean stop. Capture system playback only through an existing approved audio source.

For a Mac microphone, have the user grant microphone access to the recording app. List devices first. A final error can follow a valid device list.

```sh
ffmpeg -hide_banner -f avfoundation -list_devices true -i ''
```

Read the **audio** section, confirm the microphone with the user and replace `<audio_index>` below. A video index can refer to a different device.

```sh
test ! -e 'voice-note-001.wav' &&
ffmpeg -nostdin -n -f avfoundation -i 'none:<audio_index>' -t 15 \
  -c:a pcm_s16le 'voice-note-001.wav'
```

Without FFmpeg on Mac, use QuickTime Player → File → New Audio Recording, select the agreed input, stop on time and save to a new path.

Check the saved track and duration with FFprobe or a local player. Listen privately for silence, clipping or gaps if permitted. Report the path, duration and any missing audio or unverified checks. Keep temporary recordings separate from finished work and follow the agreed retention instructions.
