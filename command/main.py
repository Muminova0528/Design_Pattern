
from abc import ABC, abstractmethod


#  interface
class Command(ABC):
    @abstractmethod
    def execute(self):
        pass


# 
class Light:
    def turnOn(self):
        print("Chiroq yoqildi.")

    def turnOff(self):
        print("Chiroq o'chirildi.")


# 
class AirConditioner:
    def turnOn(self):
        print("Konditsioner yoqildi.")

    def turnOff(self):
        print("Konditsioner o'chirildi.")


# on
class LightOnCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turnOn()


# off
class LightOffCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turnOff()


# 6. condior on
class AirConditionerOnCommand(Command):
    def __init__(self, air_conditioner):
        self.air_conditioner = air_conditioner

    def execute(self):
        self.air_conditioner.turnOn()


# condior off
class AirConditionerOffCommand(Command):
    def __init__(self, air_conditioner):
        self.air_conditioner = air_conditioner

    def execute(self):
        self.air_conditioner.turnOff()


#  Remote Control
class RemoteControl:
    def __init__(self):
        self.command = None

    def setCommand(self, command):
        self.command = command

    def pressButton(self):
        if self.command:
            self.command.execute()
        else:
            print("Hech qanday komanda tanlanmagan!")


# main
def main():
    light = Light()
    air_conditioner = AirConditioner()

    light_on = LightOnCommand(light)
    light_off = LightOffCommand(light)

    ac_on = AirConditionerOnCommand(air_conditioner)
    ac_off = AirConditionerOffCommand(air_conditioner)

    remote = RemoteControl()

    print("=== SMART HOME SYSTEM ===")

    remote.setCommand(light_on)
    remote.pressButton()

    remote.setCommand(light_off)
    remote.pressButton()

    remote.setCommand(ac_on)
    remote.pressButton()

    remote.setCommand(ac_off)
    remote.pressButton()


if __name__ == "__main__":
    main()
