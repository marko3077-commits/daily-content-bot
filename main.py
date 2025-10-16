import discord
from discord.ext import tasks, commands
import asyncio
import random
import os
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
CHANNEL_ID = 1428151294379687977
PROMPTS_CHANNEL_ID = 1428151391259590786

quotes = [
    "Snovi ne rade dok ti ne radiš.",
    "Svaki dan je nova šansa da budeš bolji.",
    "Male navike prave velike promene.",
    "Fokusiraj se na napredak, ne na savršenstvo.",
    "Veruj u proces, ne odustaj.",
    "Veruj u sebe i uradi ono što drugi ne veruju da možeš.",
    "Svaki dan je nova šansa da napraviš promenu.",
    "Ne moraš da budeš savršen – samo budi uporan.",
    "Korak po korak vodi do cilja.",
    "I najduži put počinje jednim malim korakom.",
    "Kad ti postane teško – seti se zašto si počeo.",
    "Uspeh nije slučajnost, to je trud, upornost i učenje iz neuspeha.",
    "Najvažnija borba je ona sa samim sobom, pobedi sebe i pobedio si sve.",
    "Nemoj čekati savršen trenutak, uzmi trenutak i učini ga savršenim.",
    "Svaka prepreka je prilika da pokažeš svoju snagu i izdržiš još jače.",
    "Veliki ciljevi zahtevaju veliku hrabrost i neustrašivost.",
    "Promena počinje kada odlučiš da više ne želiš da ostaneš gde jesi.",
    "Budi uporan čak i onda kada ti se čini da je sve protiv tebe.",
    "Ne boj se neuspeha, boj se da nećeš pokušati ponovo.",
    "Tvoje granice postoje samo u tvojoj glavi, pomeri ih svaki dan.",
    "Uspeh je rezultat malih koraka koji se svakodnevno ponavljaju.",
    "Nije važno koliko sporo ideš, važno je da ne staješ.",
    "Snaga se ne meri snagom tela, već snagom volje i duha.",
    "Veruj u sebe čak i kada niko drugi ne veruje.",
    "Svi veliki ljudi su nekada počeli kao obični ljudi sa snovima.",
    "Svaki novi dan je nova prilika da postaneš bolja verzija sebe.",
]

ai_art_prompts = [
    "Napravi futurističku cyberpunk sliku grada sa neonskim svetlima",
    "Kreiraj realističan portret mačke astronauta u svemiru",
    "Generiši fantazijsku šumu sa svetlećim biljem i čarobnim stvorenjima",
    "Dizajniraj minimalističku logo ikonu modernog tech startupa",
    "Napravi surealističku sliku plutajućih ostrva u oblacima",
    "Kreiraj photorealistic sliku zalaska sunca na egzotičnoj plaži",
    "Generiši steampunk vazdušni brod iznad viktorijanskog grada",
    "Dizajniraj modernu apartman dnevnu sobu u skandinavskom stilu",
    "Napravi anime character u battle pose sa epskim pozadinom",
    "Kreiraj digitalnu umetnost apstraktnih geometrijskih oblika",
    "Generiši vintage poster dizajn inspirisan filmovima 50-tih",
    "Dizajniraj luksuzni book cover sa elegantnom tipografijom",
    "Napravi realistična sliku mythical dragon u planinskom pejzažu",
    "Kreiraj cartoon ilustraciju veselog robota koji igra muziku",
    "Generiši high-fashion fotoshoot koncept sa inovativnim kostimom",
]

writing_prompts = [
    "Napiši mi Instagram objavu sa motivacionom porukom i emotikonima, u modernom tonu",
    "Pretvori sledeću ideju u zanimljivu TikTok skriptu od 30 sekundi: [uneti ideju]",
    "Kreiraj engaging email newsletter uvod koji priča priču",
    "Napiši captivating YouTube video naslov i opis za [tema]",
    "Generiši Twitter thread sa 5 tvitova o [tvoja oblast]",
    "Napiši kreativnu kratku priču od 200 reči koja počinje sa: 'Tog dana sve se promenilo...'",
    "Kreiraj LinkedIn post koji deli važnu lekciju iz profesionalnog iskustva",
    "Napiši ubedljiv product description za [tvoj proizvod]",
    "Generiši zanimljiv blog post intro koji motiviše čitaoce da nastave dalje",
    "Kreiraj engaging Facebook objavu koja poziva na akciju",
    "Napiši personalizovanu poruku za dobrodošlicu novim pratiteljima",
    "Generiši catchy slogan za [brand ili proizvod]",
    "Kreiraj emotivnu pričuu od 100 reči o uspešnom preduzeću",
    "Napiši profesionalni bio od 50 reči za LinkedIn profil",
    "Generiši kreativni odgovor na negativan review koji pretvara situaciju u pozitivnu",
]

marketing_prompts = [
    "Kreiraj strategiju za social media kampanju za [proizvod/uslugu]",
    "Generiši 10 content idea za Instagram Reels o [tvoja nisa]",
    "Napiši email marketing kampanju od 3 mejla za lansiranje novog proizvoda",
    "Kreiraj viral TikTok trend koncept vezan za [tvoj brand]",
    "Dizajniraj marketing funnel za pretvaranje posetilaca u klijente",
    "Generiši 15 hashtag-ova za [vrstu sadržaja]",
    "Napravi plan za influencer marketing kampanju sa micro-influencerima",
    "Kreiraj landing page copy koji konvertuje posetioce",
    "Generiši ideje za user-generated content kampanju",
    "Dizajniraj storytelling strategiju za brand na društvenim mrežama",
    "Napravi plan za re-engagement email kampanju za neaktivne korisnike",
    "Kreiraj contest/giveaway strategiju za povećanje engagement-a",
    "Generiši personalizovane ad copy varijante za A/B testiranje",
    "Dizajniraj content calendar za ceo mesec",
    "Napravi cross-platform marketinšku strategiju",
]

motivation_prompts = [
    "Kako da pokreneš jutarnju rutinu koja menja život?",
    "5 navika uspešnih ljudi koje možeš primeniti danas",
    "Pretvori neuspeh u najvažniju lekciju svog života",
    "Kako da ostvariš ciljeve kada nemaš motivaciju?",
    "Moć malih koraka: Kako menjati život po 1% dnevno",
    "Savladaj svoj um: Tehnike za mentalni reset",
    "Kako da prevaziđeš strah i konačno pokreneš biznis?",
    "Produktivnost bez izgaranja: Kako raditi pametnije, ne teže",
    "Gradi samopouzdanje: Prakični koraci za svaki dan",
    "Kako da se oslobodiš negativnih misli i fokusiraš na rast?",
    "Disciplina vs Motivacija: Šta zaista vodi uspjehu?",
    "Navike milionera: Praktični mindset trikovi",
    "Kako da ostvariš viziju u stvarnost za 90 dana?",
    "Prevazilaženje prokrastinacije: Akcioni plan",
    "Mindfulness za poduzetnike: Kako ostati prisutan i fokusiran",
]

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

def generate_quote_image(text):
    width, height = 800, 400
    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)
    
    # Lista različitih gradijent boja
    gradients = [
        [(30, 60, 114), (42, 82, 152)],  # plava
        [(67, 67, 67), (0, 0, 0)],  # tamno siva
        [(106, 17, 203), (37, 117, 252)],  # ljubičasta do plave
        [(255, 95, 109), (255, 195, 113)],  # narandžasta do roze
        [(11, 72, 107), (245, 98, 23)],  # tirkizna do narandžaste
        [(44, 62, 80), (52, 152, 219)],  # tamno plava do svetlo plave
        [(235, 51, 73), (244, 92, 67)],  # crvena do narandžaste
        [(34, 193, 195), (253, 187, 45)],  # mint do žute
        [(131, 58, 180), (253, 29, 29)],  # ljubičasta do crvene
        [(20, 30, 48), (36, 59, 85)],  # midnight plava
    ]
    
    # Nasumično izaberi gradijent
    gradient_colors = random.choice(gradients)
    
    # Kreiraj gradijent pozadinu
    for i in range(height):
        r = int(gradient_colors[0][0] + (gradient_colors[1][0] - gradient_colors[0][0]) * i / height)
        g = int(gradient_colors[0][1] + (gradient_colors[1][1] - gradient_colors[0][1]) * i / height)
        b = int(gradient_colors[0][2] + (gradient_colors[1][2] - gradient_colors[0][2]) * i / height)
        draw.rectangle([(0, i), (width, i + 1)], fill=(r, g, b))

    # Učitaj font
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    except:
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)
        except:
            font = ImageFont.load_default()

    # Word wrapping logika
    max_width = width * 0.9
    words = text.split(' ')
    lines = []
    line = ""

    for word in words:
        test_line = line + (word + " ")
        bbox = draw.textbbox((0, 0), test_line, font=font)
        line_width = bbox[2] - bbox[0]
        if line_width <= max_width:
            line = test_line
        else:
            lines.append(line.strip())
            line = word + " "
    if line:
        lines.append(line.strip())

    # Izračunaj visinu teksta i poziciju
    line_height = draw.textbbox((0, 0), "A", font=font)[3] - draw.textbbox((0, 0), "A", font=font)[1]
    total_text_height = line_height * len(lines)
    y_text = (height - total_text_height) / 2

    # Nacrtaj svaku liniju teksta sa senkom
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        line_width = bbox[2] - bbox[0]
        x_text = (width - line_width) / 2
        
        # Senka za bolju čitljivost
        shadow_offset = 2
        draw.text((x_text + shadow_offset, y_text + shadow_offset), line, font=font, fill=(0, 0, 0, 180))
        draw.text((x_text, y_text), line, font=font, fill="white")
        
        y_text += line_height

    # Sačuvaj sliku
    output = BytesIO()
    img.save(output, format="PNG")
    output.seek(0)
    return output

def generate_prompt_post():
    art_prompt = random.choice(ai_art_prompts)
    writing_prompt = random.choice(writing_prompts)
    marketing_prompt = random.choice(marketing_prompts)
    motivation_prompt = random.choice(motivation_prompts)
    
    message = f"""
╔════════════════════════════════════╗
   🎨 **AI PROMPTOVI DANA** 🎨
╚════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎨 **AI ART / MIDJOURNEY / DALL-E**
📝 *Prompt:* {art_prompt}

💡 **Kako koristiti:**
1️⃣ Kopiraj ovaj prompt
2️⃣ Otvori Midjourney ili DALL-E
3️⃣ Nalepi prompt i generiši
4️⃣ Uživaj u rezultatu! ✨

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✍️ **PISANJE / CHATGPT PROMPTOVI**
📝 *Prompt:* {writing_prompt}

💡 **Kako koristiti:**
1️⃣ Kopiraj ovaj prompt
2️⃣ Otvori ChatGPT
3️⃣ Nalepi i pritisni Enter
4️⃣ Dobij gotov tekst! 📄

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 **MARKETING & IDEJE ZA SADRŽAJ**
📝 *Prompt:* {marketing_prompt}

💡 **Kako koristiti:**
1️⃣ Kopiraj ovaj prompt
2️⃣ Koristi ChatGPT ili Claude
3️⃣ Prilagodi za svoj brand
4️⃣ Primeni strategiju! 🚀

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💪 **MOTIVACIJA & MINDSET**
📝 *Tema:* {motivation_prompt}

💡 **Kako koristiti:**
1️⃣ Kopiraj ovu temu
2️⃣ Pitaj ChatGPT za detaljan plan
3️⃣ Primeni savete
4️⃣ Rasti svaki dan! 🌱

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✨ **Sačuvaj ovaj post i koristi promptove!** ✨

#AIPrompts #ChatGPT #Midjourney #Marketing #Motivacija
    """
    return message

@tasks.loop(hours=3)
async def post_quote():
    channel = bot.get_channel(CHANNEL_ID)
    if channel and isinstance(channel, discord.TextChannel):
        quote = random.choice(quotes)
        image = generate_quote_image(quote)
        file = discord.File(fp=image, filename="quote.png")
        await channel.send(content=f"💭 **{quote}**", file=file)
        print(f"✅ Objavljen citat: {quote}")
    else:
        print(f"❌ Kanal sa ID {CHANNEL_ID} nije pronađen ili nije tekstualni kanal!")

@tasks.loop(hours=3)
async def post_prompts():
    channel = bot.get_channel(PROMPTS_CHANNEL_ID)
    if channel and isinstance(channel, discord.TextChannel):
        prompt_message = generate_prompt_post()
        await channel.send(content=prompt_message)
        print(f"✅ Objavljeni AI promptovi na kanalu {PROMPTS_CHANNEL_ID}")
    else:
        print(f"❌ Kanal sa ID {PROMPTS_CHANNEL_ID} nije pronađen ili nije tekstualni kanal!")

@bot.event
async def on_ready():
    print(f"✅ Bot je online kao {bot.user}")
    if not post_quote.is_running():
        post_quote.start()
        print("📅 Automatsko objavljivanje citata je pokrenuto (svaka 3 sata)")
    if not post_prompts.is_running():
        post_prompts.start()
        print("🤖 Automatsko objavljivanje AI promptova je pokrenuto (svaka 3 sata)")

if __name__ == "__main__":
    if not TOKEN:
        print("❌ GREŠKA: DISCORD_BOT_TOKEN nije postavljen!")
        print("Molimo dodajte bot token u Replit Secrets.")
        exit(1)
    bot.run(TOKEN)
