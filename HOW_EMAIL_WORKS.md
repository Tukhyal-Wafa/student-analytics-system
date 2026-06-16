# How Email Sending Works

## Two Options Available

Your dashboard has TWO ways to send emails. Both are already built in!

### Option 1: Quick Send (Easy)
**For users who just want to send reports quickly**

What users see:
- Only need to enter recipient email
- Click "Send Report (Quick)"
- Done!

How it works (behind the scenes):
- Admin (you) creates a `.env` file with YOUR email credentials
- File stays on YOUR computer only
- Users never see your password
- All emails sent from your email automatically

### Option 2: Manual Send
**For users who want to use their own email**

What users see:
- Enter their own email
- Enter their own password
- Enter recipient
- Click send

How it works:
- Each person uses their own Gmail
- Need their own app password
- Nothing is saved
- More work but more private

---

## Setting Up Quick Send (For You as Admin)

### Step 1: Get Your Gmail App Password

1. Go to: https://myaccount.google.com/security
2. Turn on "2-Step Verification"
3. Go back to security page
4. Click "App passwords"
5. Create one for "Mail"
6. Copy the 16-character code

### Step 2: Create .env File

1. Open your project folder
2. Find file: `.env.example`
3. Copy it
4. Rename copy to: `.env` (no .example, just .env)
5. Open `.env` in Notepad
6. Fill in:

```
SENDER_EMAIL=yourschool@gmail.com
SENDER_PASSWORD=abcd efgh ijkl mnop
SENDER_NAME=Your School Name
```

7. Save and close

### Step 3: Done!

Now when anyone opens the dashboard:
- "Quick Send" works automatically
- They just enter recipient email
- Your email/password is hidden
- Emails sent from your account

---

## Is This Safe?

**YES!** Here's why:

1. **.env file is LOCAL** - Only on your computer
2. **In .gitignore** - Won't be shared/submitted
3. **Hidden from users** - They never see it
4. **You control it** - Delete anytime

---

## When to Use Which?

**Use Quick Send if:**
- Dashboard for your school/organization only
- You're okay with emails coming from one account
- You want it simple for users

**Use Manual Send if:**
- Public/shared system
- Each person should use own email
- Multiple senders needed

---

## For Your Submission

**DO NOT include .env file!**
- It's already in .gitignore
- Contains your password
- Only for your local use

Include:
- .env.example (template, no real credentials)
- EMAIL_SETUP.md (instructions)
- ADMIN_EMAIL_SETUP.md (for quick send setup)

Evaluators will see:
- Both email options work
- They can test manual send with their email
- Quick send shows proper UI (just won't work without .env)

---

## Summary

**You DON'T give me your password!**

Instead:
1. You create `.env` file locally
2. Put your credentials there
3. File stays on YOUR computer
4. Dashboard reads it automatically
5. Users just click and send

**Safe, simple, and already working!**
