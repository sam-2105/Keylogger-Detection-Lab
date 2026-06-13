rule Python_Keylogger
{
    meta:
        author = "Samuel"
        description = "Detects Python keylogger behavior"

    strings:
        $a = "pynput"
        $b = "Listener"
        $c = "on_press"
        $d = "on_release"

    condition:
        all of them
}