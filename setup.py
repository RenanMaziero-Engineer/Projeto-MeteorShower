from cx_Freeze import setup, Executable 

executables = [Executable("main.py")]

setup( 
    name="MeteorShoer", 
    version="1.0", 
    description="MeteorShoer Game", 
    executables=executables 
) 