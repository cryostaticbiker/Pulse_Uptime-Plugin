# Pulse_Uptime-Plugin

A repository that hosts the Uptime plugin for Discord framework "Pulse", created by cryostaticbiker.

## Overview

The **Uptime** plugin is a simple example plugin for the Pulse Discord framework. It registers a single slash command, `/uptime`, which displays runtime information about the bot in an ephemeral embed visible only to the user who executes the command.

Besides serving as a useful utility, the plugin is intentionally written to be easy to read, making it a good starting point for developers interested in creating their own Pulse plugins.

## Features

* Displays the bot's current uptime.
* Shows the bot's Discord status.
* Displays the platform(s) Discord reports the bot as connected from (Desktop, Web, or Mobile, when available).
* Shows the current gateway latency (ping).
* Sends responses as ephemeral embeds.

## File Structure

```
plugins/
└── uptime/
    ├── plugin.py
    └── plugin.json
```

## File Descriptions

### `plugin.py`

The main plugin implementation.

This file contains all of the plugin's functionality, including:

* The `setup()` function, which Pulse calls when loading the plugin.
* Registration of the `/uptime` slash command.
* Creation of the status embed returned to the user.
* Helper functions for formatting uptime into a human-readable format.
* Functions that determine the bot's current Discord status.
* Functions that determine which platform(s) Discord reports the bot as using (Desktop, Web, or Mobile).

The plugin demonstrates several common concepts used when writing Pulse plugins:

* Registering slash commands with the Plugin API.
* Accessing the running bot instance.
* Reading bot properties such as latency and startup time.
* Building Discord embeds.
* Working with Discord interactions.
* Organizing reusable helper functions.

### `plugin.json`

The plugin manifest.

This file contains the metadata Pulse uses when discovering and loading the plugin.

It includes information such as:

* Plugin identifier
* Display name
* Plugin version
* Compatible Pulse framework versions
* Plugin description
* Author information
* Plugin dependencies

The manifest allows Pulse to validate compatibility and load the plugin correctly.

## Command

### `/uptime`

Displays an ephemeral embed containing:

* Bot uptime
* Discord status
* Connection platform(s), when available
* Current gateway latency (ping)

## Purpose

The Uptime plugin serves two primary purposes:

1. Provide a quick utility command for checking the bot's current runtime and connection information.
2. Act as a reference implementation for developers creating plugins for the Pulse framework.

Its small, self-contained design makes it a practical example of the Pulse plugin architecture and API.
