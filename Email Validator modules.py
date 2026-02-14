import validator
from validator import validate_email
email = 'test#test.com'
if validate_email(email):
  print('Email is valid')
else:
  print('Email is bad') 