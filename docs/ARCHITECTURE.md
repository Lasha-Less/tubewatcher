# TubeWatcher Architecture and Tech Stack

TubeWatcher is a local Windows companion to AudioScribe. It monitors one YouTube channel, hands eligible uploads and completed livestreams to AudioScribe, and saves each video’s title and description in a matching JSON file.

## Application and Configuration

Use Python for the monitoring and download workflow, with a command-line interface and a small Tkinter desktop app using ttk widgets. Both interfaces share the same workflow and settings. The desktop app shows monitoring status and provides settings for the channel, check interval, and alert options. Only one monitoring process writes state at a time.

## YouTube Monitoring

Check immediately on startup, then at the configured interval. Provide a one-off check for testing. Resolve the channel handle to its uploads playlist, read the playlist across pages as needed, and fetch video metadata using the video ID. Use a YouTube Data API key for public data. [YouTube Data API documentation](https://developers.google.com/youtube/data/guides/implementation/videos)

On the first successful channel check, skip existing uploads and watchable replays. A stream already scheduled or underway still qualifies once its replay is available. Track pending streams across checks and restarts. On later starts, resume from saved progress and look for videos that became available while TubeWatcher was closed.

## AudioScribe Integration

Build a plain YouTube watch URL from the video ID and pass it with the output directory to AudioScribe’s video command as separate process arguments. Send one video per call. Check the process exit code and JSON result. On success, use the item’s file_path to locate the saved video and write the title and description to a separate JSON file beside it.

## Saved State and Recovery

Keep one local state.json file, separate from the per-video JSON files. Store the channel’s starting point, the last successful scan, and the status of each video by YouTube video ID. Record the saved video path, completion of the metadata write, and any pending retry. Replace the state file atomically.

Downloads and JSON writes each get up to three attempts. Retry five minutes after the first failure and fifteen minutes after the second. Retry timing is independent of the channel-check interval and survives restarts. After the third failure, show which step failed and allow a manual retry. Reuse an existing verified download when recovering from an interruption or retrying the JSON write.

## Notifications

Aim to provide independently configurable Windows desktop, email, and phone push alerts when a new upload or replay is ready. Report each delivery failure separately so that it does not interrupt other alerts, the download, or the JSON write. Evaluate Brevo for email and ntfy for phone push. Keep each channel in the release if its setup and external dependencies are acceptable.

## Feasibility Checks

- YouTube. The Lama Lena Teachings uploads playlist returned the 29 November 2026 Q&A replay (Lxk9PVWXi3w). A second API request returned its title, full description, and actual broadcast end time.

- AudioScribe. A Windows test returned exit code 0 and a JSON result with the exact MP4 path. A failed test returned a JSON error and an empty file path.

## Checks During Implementation

Observe a future livestream to verify discovery and replay readiness around the end of the broadcast. Check which output stream carries AudioScribe’s separate job_id line and verify that failures produce a usable exit code. Test desktop, email, and phone push independently before finalizing release scope.

## System Components

Both interfaces start or control the same monitoring workflow. The workflow decides what is eligible and what to retry. The components it calls handle YouTube requests, downloads, local files, and alerts.

```mermaid
flowchart TD
    cli["Command-line interface"] --> workflow
    ui["Windows desktop UI"] --> workflow
    workflow["Shared TubeWatcher workflow<br/>Eligibility, scheduling, retries and status"]
    workflow --> youtube["YouTube API<br/>Discover uploads and read metadata"]
    workflow --> audioscribe["AudioScribe CLI<br/>Download video and report its path"]
    workflow --> files["Local files<br/>Save settings, state and video metadata"]
    workflow --> notifications["Notifications<br/>Desktop, email and phone push"]
```

Original diagram retained for comparison:

![The command-line interface and Windows desktop UI both use the shared TubeWatcher workflow. The workflow connects to the YouTube API, AudioScribe CLI, local files, and notifications.](assets/architecture-components-original.png)

## Design Patterns and Rationale

- **Shared workflow.** The CLI and desktop UI use the same eligibility, retry, and status rules. This keeps the two interfaces consistent and lets tests exercise the common behavior directly.

- **Proposed Adapter for AudioScribe.** A small adapter would build the command and translate the exit code and JSON into a TubeWatcher download result. The workflow would work with success, failure, and file path while the adapter handles the CLI details.

- **Proposed notification providers.** Give desktop, email, and phone push a common way to send an alert and report an outcome. This is a simple use of Strategy if the providers share that contract. It lets each enabled channel run independently and keeps provider-specific setup out of the workflow.

The component boundaries describe the intended design. Package and class names can be chosen as the first slices show what code the boundaries actually need.

## Processing a New Replay

This sequence shows the successful path for an eligible replay. An upload follows the same path once TubeWatcher determines it is ready.

```mermaid
sequenceDiagram
    participant youtube as YouTube API
    participant watcher as TubeWatcher
    participant audioscribe as AudioScribe
    participant files as Local files
    watcher->>youtube: Check uploads
    youtube-->>watcher: Return video metadata
    Note over youtube,watcher: Check eligibility and replay readiness
    watcher->>audioscribe: Download one video
    audioscribe-->>watcher: Return result and path
    watcher->>files: Record successful download in state
    watcher->>files: Write matching metadata JSON
    watcher->>files: Mark processing complete
```

Original diagram retained for comparison:

![TubeWatcher checks YouTube and receives video metadata, confirms eligibility and replay readiness, then calls AudioScribe. When it receives the result and file path, it records the download, writes the matching metadata JSON, and marks processing complete in local state.](assets/architecture-sequence-original.png)

- **Replay still unavailable.** Keep it pending and check again later.

- **Download fails.** Record that failure and retry the download. After the final automatic attempt, make the failed step visible and allow a manual retry.

- **JSON write fails.** Keep the verified video and retry the JSON write from its saved path.

Dispatch enabled alerts when the replay is ready. Alert delivery runs independently of the video and JSON steps.
