
# ==========================================
# CYBERGUARD v1.0
# PERSONAL SECURITY MONITORING SYSTEM
# ==========================================

print('=' * 80)
print('CYBERGUARD v1.0')
print('PERSONAL SECURITY MONITORING SYSTEM')
print('=' * 80)

print('Welcome, Security Analyst!')
print('Your mission is to monitor account information and identify potential threats.')
print('Starting security assessment...\n')

# ==========================================
# USER INFORMATION COLLECTION
# ==========================================

print('COMPLETE THIS FORM')

username = input('Enter your username: ')
email = input('Enter your email address: ')
password = input('Enter your password: ')

age = int(input('Enter your age: '))
ip_address = input('Enter the IP address: ')
failed_attempts = int(input('How many failed login attempts?: '))

account_status = input('Account status (Active or Inactive): ')

# Converting account status into Boolean

if account_status == 'Active':
    account_status = True
else:
    account_status = False

# ==========================================
# PASSWORD STRENGTH CHECKER
# ==========================================

password_length = len(password)

if password_length < 8:
    strength = 'WEAK'

elif password_length <= 11:
    strength = 'MODERATE'

else:
    strength = 'STRONG'

# ==========================================
# SECURITY THREAT DETECTION
# ==========================================

if failed_attempts == 0:
    threat_message = 'No failed login attempts detected.'

elif failed_attempts < 5:
    threat_message = 'Low security alert: Failed login attempts detected.'

else:
    threat_message = '[CRITICAL] Possible brute-force attack detected!'

# ==========================================
# FINAL SECURITY STATUS
# ==========================================

if account_status == False:
    threat_level = 'INACTIVE'

elif failed_attempts >= 5:
    threat_level = 'HIGH'

else:
    threat_level = 'LOW'

# ==========================================
# CYBERGUARD SECURITY REPORT
# ==========================================

print('\n')
print('=' * 80)
print('CYBERGUARD SECURITY REPORT')
print('=' * 80)

# USER INFORMATION

print('\nUSER INFORMATION')
print('-' * 80)

print('Username:', username)
print('Email Address:', email)
print('Age:', age)
print('IP Address:', ip_address)

if account_status == True:
    print('Account Status: ACTIVE')
else:
    print('Account Status: INACTIVE')

# SECURITY ANALYSIS

print('\nSECURITY ANALYSIS')
print('-' * 80)

print('Password Assessment:', strength)
print('Failed Login Attempts:', failed_attempts)

# THREAT DETECTION

print('\nTHREAT DETECTION')
print('-' * 80)

if account_status == False:
    print('[WARNING] Account access is currently disabled.')

if failed_attempts == 0:
    print('[SAFE] No failed login attempts detected.')

elif failed_attempts < 5:
    print('[WARNING] Low number of failed login attempts.')

else:
    print('[CRITICAL] Multiple failed login attempts!')
    print('[WARNING] Possible brute-force attack detected!')

# FINAL SECURITY STATUS

print('\nFINAL SECURITY STATUS')
print('-' * 80)

print('THREAT LEVEL:', threat_level)

# RECOMMENDATION

print('\nRECOMMENDATION:')

if threat_level == 'HIGH':
    print('Investigate the login activity and')
    print('secure the account immediately.')

elif threat_level == 'INACTIVE':
    print('The account is currently disabled.')
    print('Verify whether this account should remain inactive.')

else:
    print('No critical login threat detected.')
    print('Continue monitoring account activity.')

# END OF REPORT

print('\n' + '=' * 80)
print('END OF SECURITY REPORT')
print('=' * 80)
