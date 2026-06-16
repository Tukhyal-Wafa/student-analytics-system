# Setting Up Pre-configured Email (Quick Send)

## For Administrators Only

If you want users to send emails without entering credentials each time, you can pre-configure the sender email.

### Step 1: Get Your Gmail App Password

Follow the normal Gmail setup in EMAIL_SETUP.md to get your 16-character app password.

### Step 2: Create .env File

1. Find the file `.env.example` in your project folder
2. Copy it and rename the copy to `.env` (just .env, no .example)
3. Open `.env` in Notepad
4. Fill in your details:

```
SENDER_EMAIL=yourschool@gmail.com
SENDER_PASSWORD=abcd efgh ijkl mnop
SENDER_NAME=Springfield High School
```

5. Save and close

### Step 3: That's It!

Now when users open the dashboard:
- They'll see "Quick Send" tab
- They only enter recipient email
- Your credentials are used automatically
- Your email/password stays hidden

## Security

**Is this safe?**
- YES! The .env file is on YOUR computer only
- It's in .gitignore (won't be shared/submitted)
- Only you can see it
- Users never see your credentials

**Who can use Quick Send?**
- Anyone using the dashboard on YOUR computer
- Reports will be sent from YOUR email
- Good for: School admin, teachers with permission

## Alternative: Let Users Enter Their Own

If you don't want to pre-configure:
- Users use "Custom Email Settings" tab
- Each user enters their own email credentials
- Nothing is saved
- More secure for public systems

## Which to Use?

**Use Quick Send if:**
- Dashboard is for your school only
- You're okay with all emails coming from your account
- You want it simple for users

**Use Custom Settings if:**
- Multiple people with different emails
- Public/shared system
- Each person should use their own email
