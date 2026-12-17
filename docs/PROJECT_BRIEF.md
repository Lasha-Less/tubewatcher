# TubeWatcher Project Brief

TubeWatcher is a Windows companion to AudioScribe. It monitors a YouTube channel and automates downloads and metadata capture for new uploads and completed livestreams.

## Initial Scope

- Run locally with a command-line interface and a simple desktop app. Use Settings to choose one YouTube channel, how often to check it, and which alerts to enable.

- On the first successful check of a channel, skip existing uploads and watchable replays. A livestream already scheduled or underway qualifies once its recording is available.

- Capture each eligible video’s URL, title, and description. Pass the URL to AudioScribe to download the video.

- Save the title and description in a separate JSON file associated with the downloaded video.

- Aim to offer Windows desktop, email, and phone push alerts when a new upload or replay is ready. Make each channel independently configurable and assess email and push setup before finalizing release scope.

## Acceptance Criteria

- After the first successful check, a new upload or newly available replay produces a downloaded video and its matching JSON file.

- After a restart, resume from saved progress and process eligible videos that became available while TubeWatcher was closed. Repeated detections create no duplicate files.

- Video downloads and JSON writes each get up to three attempts. A final failure is visible and the failed step can be retried manually. A JSON retry reuses the saved video.

## Design Decisions

The Architecture & Tech Stack document covers upload detection and replay availability, the AudioScribe integration, saved progress, and notification delivery.
