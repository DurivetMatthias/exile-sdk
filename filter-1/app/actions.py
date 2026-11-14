from app.categories import *
from app.conditions import Condition


class PlayAlertSound(Condition):
    def __init__(
        self,
        sound: BASIC_SOUND,
        volume: VOLUME = VOLUME.MEDIUM,
    ):
        self.sound = sound
        self.volume = volume

    def __str__(self):
        return f"""
            PlayAlertSound {self.sound} {self.volume}
        """


class MinimapIcon(Condition):
    def __init__(
        self,
        size: SIZE,
        color: COLOR,
        shape: SHAPE,
    ):
        self.size = size
        self.color = color
        self.shape = shape

    def __str__(self):
        return f"""
            MinimapIcon {self.size} {self.color} {self.shape}
        """


class NoIcon(Condition):
    def __str__(self):
        return """
            MinimapIcon -1
        """


class PlayEffect(Condition):
    def __init__(
        self,
        color: COLOR,
    ):
        self.color = color

    def __str__(self):
        return f"""
            PlayEffect {self.color}
        """


class SetFontSize(Condition):
    def __init__(
        self,
        size: FONT_SIZE,
    ):
        self.size = size

    def __str__(self):
        return f"""
            SetFontSize {self.size}
        """


class SetBorderColor(Condition):
    def __init__(
        self,
        rgb: RGB,
    ):
        self.rgb = rgb

    def __str__(self):
        return f"""
            SetBorderColor {self.rgb}
        """


class SetBackgroundColor(Condition):
    def __init__(
        self,
        rgb: RGB,
    ):
        self.rgb = rgb

    def __str__(self):
        return f"""
            SetBackgroundColor {self.rgb}
        """


class SetTextColor(Condition):
    def __init__(
        self,
        rgb: RGB,
    ):
        self.rgb = rgb

    def __str__(self):
        return f"""
            SetTextColor {self.rgb}
        """


class CustomAlertSound(Condition):
    def __init__(
        self,
        audio_file: str,
        volume: VOLUME = VOLUME.MEDIUM,
    ):
        self.audio_file = audio_file
        self.volume = volume

    def __str__(self):
        return f"""
            CustomAlertSound "{self.audio_file}" {self.volume}
        """
