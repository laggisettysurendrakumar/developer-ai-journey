# 08 — Multimodal Models: Images, Audio and Video

## Start here: Choose the simplest input that keeps the necessary evidence

A multimodal model may handle inputs such as images or audio along with text. Use another format when it contains evidence that copying plain text would lose. Do not assume every model or endpoint supports the same inputs, and don't send an entire screenshot when a short redacted excerpt is enough.

### Worked example

Imagine a synthetic screenshot shows a chart titled “request latency in milliseconds,” a point labeled 240, and a logo. A text-only task can use the title and point as transcribed text. A visual task such as identifying which series the point belongs to needs the legend or layout too. The logo is not evidence for either question.

### Try it yourself

Draw a tiny chart with a point labeled 240 and remove the units. Ask yourself how the app should answer “Was latency 240 seconds?” Compare with the same chart with the label restored.

**Expected result:** Without units it should say the unit is unknown. With the original label it's 240 milliseconds, not seconds. This is an evidence exercise, not a benchmark of a real image model.

## Reference notes

Read the details below after you can explain the example in your own words.

## What does multimodal mean?

A text-only model works with text input and output. A multimodal model can process or generate more than one kind of content, such as text, images, audio, or video.

The exact capabilities vary by model and API. A model that accepts images does not necessarily support every audio or video feature.

## 1. Image input

An application may send a question with one or more images. Possible use cases:
- Explain a screenshot of an error.
- Extract information from a diagram.
- Describe a product photo.
- Compare visual differences between two images.

Image input raises practical questions about supported formats, size, resolution, detail level, and privacy. Do not send sensitive screenshots to an external provider unless the data policy allows it.

## 2. Audio

Audio systems may support speech recognition, transcription, speech generation, or real-time speech interaction. Distinguish:
- Speech-to-text: convert spoken audio into text.
- Text-to-speech: generate audio from text.
- Audio understanding: process audio for content or meaning.
- Real-time audio: interactive low-latency speech experiences.

Check language coverage, latency, supported formats, and how audio data is retained.

## 3. Video

Some model workflows can analyse video or sequences of frames. An application may need to sample frames, extract audio, and manage timestamps. Video can generate significant data and cost, so select only the information needed for the task.

## 4. Application design considerations

- Validate media type, dimensions, and file size.
- Enforce upload limits and malware scanning where appropriate.
- Remove sensitive metadata when required.
- Store original media in a protected storage service.
- Pass only authorised media to the model.
- Keep references to input assets and processing versions.
- Handle unsupported media and partial processing.
- Evaluate outputs against human-labelled examples.

## Practice exercise

Design a screenshot helper for developers. Describe the upload validation, storage, access control, model capability check, response validation, and retention policy. Use synthetic screenshots for implementation practice.

## Self-check

- What makes a model multimodal?
- How are speech-to-text and text-to-speech different?
- Why can video processing be more expensive than a short text prompt?
- Why should image uploads be validated before model processing?
- Why must the application retain its own access control?

## Official references

- OpenAI image inputs: https://platform.openai.com/docs/guides/images
- OpenAI audio: https://platform.openai.com/docs/guides/audio
- OpenAI video: https://platform.openai.com/docs/guides/video
