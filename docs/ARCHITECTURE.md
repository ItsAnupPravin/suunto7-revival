# Architecture

The watch retains stock firmware and Suunto services. The host will select one authorized ADB endpoint and run allowlisted read-only commands. Capture stdout and errors under local/ with restricted access. Treat unsupported commands as missing evidence.
Generate a separate summary from approved fields only. Review it before GitHub submission. Keep phone sync separate from standalone audio tests.
Future Python modules should invoke platform tools with argument arrays, explicit targets and timeouts. Separate reporting from approved writes and record reversal steps locally.
