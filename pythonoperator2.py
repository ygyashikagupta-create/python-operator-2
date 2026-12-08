day=input('what day is it (monday to sunday)')
weather=input('enter the type of weather (like sunny or rainy)')
homework=input('is your homework done(yes or no)')
if day=='thursday':
  print('do not go out to play')

elif day=='monday' or day=='wednesday':
  print('do not go out to play')
elif weather=='sunny' and homework=='yes':
  print('great weather and homework is also done , you can go out to play')
elif not(homework=='yes'):  print('finish it before going out')
else:
  print('invalid input')
