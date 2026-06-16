# Administrator Email Setup

## Setting Up Quick Send Feature

This lets users send emails without entering credentials each time. Your email stays hidden and secure.

## Step 1: Get Gmail App Password

1. Go to https://myaccount.google.com/security
2. Enable "2-Step Verification"
3. Click "App passwords"
4. Generate password for "Mail"
5. Copy the 16-character code

## Step 2: Create .env File

1. Find `.env.example` in your project folder
2. Make a copy of it
3. Rename the copy to just `.env`
4. Open `.env` in Notepad
5. Edit these lines:

```
SENDER_EMAIL=yourschool@gmail.com
SENDER_PASSWORD=abcd efgh ijkl mnop
SENDER_NAME=Your School Name
```

6. Save and close

## Step 3: Test It

1. Run dashboard: `streamlit run dashboard.py`
2. Go to Reports page
3. You should see "Quick Send" tab working
4. Users only need to enter recipient email

## File Structure

```
Task-no-1/
├── .env (your credentials - NOT shared)
├── .env.example (template - can be shared)
└── .gitignore (ensures .env isn't shared)
```

## Security

**Is this safe?**
YES! Here's why:
- `.env` file is on YOUR computer only
- It's in `.gitignore` (won't be submitted/shared)
- File permissions: Only you can read it
- Users never see your credentials

**What users see:**
- "Quick Send" button
- Field to enter recipient email only
- "Send Report Now" button
- No passwords visible anywhere

## Important Notes

1. **Never submit .env file** - It's in .gitignore already
2. **Keep .env.example** - Others can copy it to set up their own
3. **One email for all** - All reports sent from your email
4. **Change password anytime** - Just update .env file

## Disable Quick Send

To turn it off:
- Delete `.env` file or
- Remove your credentials from it

Users will then use "Custom Email Settings" tab instead.

## For Public Systems

If multiple people need different emails:
- Don't set up `.env`
- Let each user use "Custom Email Settings"
- Each person uses their own email
- More secure for public access

## Troubleshooting

**Quick Send tab shows warning**
- Make sure .env file exists (not .env.example)
- Check SENDER_EMAIL and SENDER_PASSWORD are filled
- Restart dashboard

**Authentication failed**
- Verify app password is correct (16 characters)
- No extra spaces
- Generate new app password if needed

That's it! Quick Send makes it easy for your users while keeping your credentials secure.
