def clear():
    print("\033c", end="")

def convert(time):
    while True:
        try:
            hours, minutes = time.split(":")
            if len(minutes) != 2 or len(hours) > 2:
                raise ValueError
            minutes = int(minutes)
            hours = int(hours)
            if minutes > 60 or hours > 24:
                raise ValueError
            minutes = minutes/60
            hours = hours + minutes
            break
        except ValueError:
            clear()
            time = input(f'Cookbot: "{time}"...? what?? dawg I need a number in a 24-hour XX:XX format. Gimme that or I finna crash out\n\nYou: ')
    return hours, time

def main():
  clear()
  time = input("Cookbot: So what's the time gng\n\nYou: ")
  converted_time, time = convert(time)
  clear()
  if converted_time >= 5 and converted_time <= 8:
      print(f"Cookbot: {time}? ight, brekkie time\n")
  elif converted_time >= 11 and converted_time <= 14:
      print(f"Cookbot: {time}? ight, lunch time\n")
  elif converted_time >= 18 and converted_time <= 24:
      print(f"Cookbot: {time}? ight, dinner time\n")
  else:
      print(f"Cookbot: {time}? yea goodluck starvin lil bro\n")

if __name__ == "__main__":
    main()