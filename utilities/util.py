
import os

START_SEQUENCE = "\033[90m" #CODE FOR  GREY
END_SEQUENCE =  "\033[0m"   #ANSI excape code to reset  textt color 

def log(text):
  if os.getenv("DEBUG") == "True":
    print(f"  {START_SEQUENCE}{text}{END_SEQUENCE}")