# MAIN MENU
main_menu = "⚔️ NUMBER SHOT\n📊 BIGG SMALL\nℹ️ HELP"

game_menu = (
    "DK WIN NUMBER SHOT ✅\n"
    "HGZY GAME NUMBER SHOT ✅\n"
    "🔙 BACK\n"
    "🏠 HOME"
)

bigg_small_menu = (
    "0 LEVEL BIIGG SMLL WINN ✅\n"
    "1 LEVEL BIIGG SMLL WINN ✅\n"
    "🔙 BACK\n"
    "🏠 HOME"
)

# START
when start:
    say "🔥 NUMBER SHOT\n\n👋 স্বাগতম {user.first_name}!\n\n👇 নিচের মেনু থেকে একটি অপশন বেছে নিন:" keyboard main_menu

# NUMBER SHOT
when text "⚔️ NUMBER SHOT":
    say "👇 একটি গেম বেছে নিন:" keyboard game_menu

# DK WIN
when text "DK WIN NUMBER SHOT ✅":
    say "🎯 DK WIN NUMBER SHOT\n\nসার্ভার অ্যাক্টিভেশন সম্পর্কে বিস্তারিত জানতে যোগাযোগ করুন।" keyboard "🔙 BACK\n🏠 HOME"

# HGZY GAME
when text "HGZY GAME NUMBER SHOT ✅":
    say "🎯 HGZY GAME NUMBER SHOT\n\nসার্ভার অ্যাক্টিভেশন সম্পর্কে বিস্তারিত জানতে যোগাযোগ করুন।" keyboard "🔙 BACK\n🏠 HOME"

# BIGG SMALL
when text "📊 BIGG SMALL":
    say "🎯 BIGG SMALL\n\n👇 নিচের একটি অপশন বেছে নিন:" keyboard bigg_small_menu

# 0 LEVEL
when text "0 LEVEL BIIGG SMLL WINN ✅":
    say "আপনি ০ লেভেল নির্বাচন করেছেন।" keyboard "🔙 BACK\n🏠 HOME"

# 1 LEVEL
when text "1 LEVEL BIIGG SMLL WINN ✅":
    say "আপনি ১ লেভেল নির্বাচন করেছেন।" keyboard "🔙 BACK\n🏠 HOME"

# HELP
when text "ℹ️ HELP", "/help":
    say "👥 আমাদের গ্রুপ যোগাযোগ লিংক:\nhttps://t.me/ViPNUMBERSHOT120" keyboard main_menu

# BACK
when text "🔙 BACK":
    say "👇 আগের মেনুতে ফিরে যেতে নিচের অপশন বেছে নিন:" keyboard main_menu

# HOME
when text "🏠 HOME":
    say "🔥 NUMBER SHOT\n\n👇 নিচের মেনু থেকে একটি অপশন বেছে নিন:" keyboard main_menu
