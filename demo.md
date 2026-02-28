# Recording CLI demo with ASCIINEMA

Notes for myself to track how I built the animated GIFs in the presentation.

### Install asciinema

```bash
brew install asciinema
```

Recording command Help:

```bash
CLUS25-BRKETI-1008 $ asciinema rec -h
usage: asciinema rec [-h] [--stdin] [--append] [--raw] [--overwrite] [-c COMMAND] [-e ENV] [-t TITLE] [-i IDLE_TIME_LIMIT] [--cols COLS] [--rows ROWS] [-y] [-q] [filename]

positional arguments:
  filename              filename/path to save the recording to

options:
  -h, --help            show this help message and exit
  --stdin               enable stdin recording, disabled by default
  --append              append to existing recording
  --raw                 save only raw stdout output
  --overwrite           overwrite the file if it already exists
  -c, --command COMMAND
                        command to record, defaults to $SHELL
  -e, --env ENV         list of environment variables to capture, defaults to SHELL,TERM
  -t, --title TITLE     title of the asciicast
  -i, --idle-time-limit IDLE_TIME_LIMIT
                        limit recorded idle time to given number of seconds
  --cols COLS           override terminal columns for recorded process
  --rows ROWS           override terminal rows for recorded process
  -y, --yes             answer "yes" to all prompts (e.g. upload confirmation)
  -q, --quiet           be quiet, suppress all notices/warnings (implies -y)
```

Playback command help:

```bash
01-basic_chat $ asciinema play -h
usage: asciinema play [-h] [-i IDLE_TIME_LIMIT] [-s SPEED] [-l] [-m]
                      [--out-fmt {raw,asciicast}] [--stream {o,i}]
                      filename

positional arguments:
  filename              local path, http/ipfs URL or "-" (read from stdin)

options:
  -h, --help            show this help message and exit
  -i, --idle-time-limit IDLE_TIME_LIMIT
                        limit idle time during playback to given number of seconds
  -s, --speed SPEED     set playback speed (can be fractional)
  -l, --loop            loop loop loop loop
  -m, --pause-on-markers
                        automatically pause on markers
  --out-fmt {raw,asciicast}
                        select output format
  --stream {o,i}        select stream to play
```

### Record session

```bash
asciinema rec --quiet --cols 80 --row 20 recording.cast
```

Exit the recording session via "<ctrl-d>" or "exit" (in short, exiting the shell).

Considerations:

- Set screen column and width.  Playback on narrow screens results in ad-hoc line wraps.

### Playback session

Note, you'll want to clean up the output in various ways, such as speed up the playback, reduce the delays in output based on pauses between commands or slow output, etc.

```bash
asciinema play -i 0.25 -s 1.5 basic_chat.cast
```

### Convert to animated gif

```bash
agg --idle-time-limit 0.25 --speed 1.5 basic_chat.cast basic_chat.gif
```
