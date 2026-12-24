# libimobiledevice

Group: iOS devices
Command: `idevice_id`

## Job

Talk to a connected iOS device: list devices, read info, take screenshots.

## When to use

- Reach for idevice_id when checking whether a device is connected.
- Do not pair or unpair unless asked.

## Features that matter

- `idevice_id -l` lists device UDIDs.
- `ideviceinfo` reads device properties.

## Related tools

Read in this order: `libimobiledevice`, then `ideviceinstaller`, then `ios-deploy`.

## Live help

`idevice_id --help`
