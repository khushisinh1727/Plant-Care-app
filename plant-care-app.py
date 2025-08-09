import streamlit as st
import datetime
import random
from PIL import Image
import pandas as pd
import matplotlib.pyplot as plt
import io
import base64

# Set page configuration
st.set_page_config(
    page_title="Taking Care of Plants",
    page_icon="🌱",
    layout="wide"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #2e7d32;
        text-align: center;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #43a047;
        text-align: center;
        margin-bottom: 20px;
    }
    .tip-box {
        padding: 20px;
        border-radius: 10px;
        background-color: #e8f5e9;
        margin: 10px 0;
    }
    .plant-card {
        padding: 15px;
        border-radius: 10px;
        background-color: #f1f8e9;
        margin: 10px 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    </style>
""", unsafe_allow_html=True)

# Sample plant data
plant_data = {
    "Succulents": {
        "description": "Succulents are drought-resistant plants that store water in their leaves, stems, or roots.",
        "water": "Infrequent, only when soil is completely dry (every 2-3 weeks)",
        "sunlight": "Bright, direct to indirect sunlight",
        "soil": "Well-draining cactus or succulent mix",
        "humidity": "Low humidity preferred",
        "temperature": "65-80°F (18-27°C)",
        "difficulty": "Easy",
        "image": "https://images.unsplash.com/photo-1459411552884-841db9b3cc2a",
        "tips": [
            "Never water on a fixed schedule; check soil dryness first",
            "Most succulents enter dormancy in winter and need even less water",
            "Rotate your succulents periodically for even growth"
        ]
    },
    "Ferns": {
        "description": "Ferns are flowerless plants with delicate, feathery foliage that thrive in humid environments.",
        "water": "Frequent, keep soil consistently moist",
        "sunlight": "Low to medium, indirect light",
        "soil": "Rich, organic potting mix with good drainage",
        "humidity": "High humidity required",
        "temperature": "65-75°F (18-24°C)",
        "difficulty": "Moderate",
        "image": "https://images.unsplash.com/photo-1596901934177-c7fd9e4d5a5d",
        "tips": [
            "Mist ferns regularly to increase humidity",
            "Keep away from heaters and air conditioners which can dry them out",
            "Trim brown fronds at the base to encourage new growth"
        ]
    },
    "Herbs": {
        "description": "Herbs are culinary and medicinal plants that can be grown indoors or outdoors.",
        "water": "Moderate, when top inch of soil feels dry",
        "sunlight": "Bright, direct sunlight (6+ hours)",
        "soil": "Well-draining potting mix",
        "humidity": "Moderate humidity",
        "temperature": "65-75°F (18-24°C)",
        "difficulty": "Easy",
        "image": "https://images.unsplash.com/photo-1592040177939-70d30b77503c",
        "tips": [
            "Harvest herbs regularly to promote bushier growth",
            "Most herbs prefer to dry out slightly between waterings",
            "Pinch off flower buds to keep plants producing leaves longer"
        ]
    },
    "Flowering Plants": {
        "description": "Flowering plants add color and sometimes fragrance to indoor or outdoor spaces.",
        "water": "Moderate to frequent, depending on species",
        "sunlight": "Medium to bright, indirect light",
        "soil": "Rich potting mix with good drainage",
        "humidity": "Moderate to high, depending on variety",
        "temperature": "65-75°F (18-24°C)",
        "difficulty": "Moderate",
        "image": "https://images.unsplash.com/photo-1520412099551-62b6bafeb5bb",
        "tips": [
            "Deadhead spent blooms to encourage more flowers",
            "Feed with a phosphorus-rich fertilizer during blooming season",
            "Many flowering plants need a rest period after blooming"
        ]
    },
    "Tropical Plants": {
        "description": "Tropical plants are exotic species that originate from warm, humid climates.",
        "water": "Frequent, keep soil consistently moist",
        "sunlight": "Bright, indirect light",
        "soil": "Rich, well-draining potting mix",
        "humidity": "High humidity required",
        "temperature": "70-85°F (21-29°C)",
        "difficulty": "Moderate to Hard",
        "image": "https://images.unsplash.com/photo-1545239705-1564e58b9e4a",
        "tips": [
            "Group tropical plants together to increase humidity",
            "Use a humidifier or pebble tray for additional moisture",
            "Keep away from cold drafts and sudden temperature changes"
        ]
    },
    "Cacti": {
        "description": "Cacti are spiny desert plants adapted to hot, dry environments.",
        "water": "Very infrequent, only when completely dry (every 3-4 weeks)",
        "sunlight": "Bright, direct sunlight",
        "soil": "Very well-draining cactus mix",
        "humidity": "Very low humidity preferred",
        "temperature": "65-90°F (18-32°C)",
        "difficulty": "Very Easy",
        "image": "https://images.unsplash.com/photo-1551888419-7b7a520fe0ca",
        "tips": [
            "Cacti need even less water in winter during dormancy",
            "Use terracotta pots to help soil dry faster",
            "Protect from extreme afternoon sun in summer which can cause sunburn"
        ]
    }
}

# Daily plant care tips
daily_tips = [
    "Water plants in the morning to reduce evaporation and fungal growth.",
    "Yellow leaves often indicate overwatering, while brown leaf edges suggest underwatering.",
    "Most houseplants need less water in winter months during their dormant period.",
    "Wipe large-leaved plants with a damp cloth to remove dust and help them photosynthesize better.",
    "Group plants with similar watering and light needs together for easier care.",
    "Rotating your plants a quarter turn weekly promotes even growth.",
    "If you're unsure whether to water, check the soil with your finger - when in doubt, wait a day.",
    "Most plants grow toward light sources, so rotate them occasionally for even growth.",
    "Plants in terra cotta pots dry out faster than those in plastic or ceramic containers.",
    "Adding pebbles to drainage trays with water increases humidity around plants.",
    "Save used coffee grounds to mix into soil as a natural fertilizer for acid-loving plants.",
    "Inspect the undersides of leaves regularly for early signs of pest infestations.",
    "Pruning encourages bushier growth in many plants.",
    "Let tap water sit overnight before watering to allow chlorine to dissipate."
]

# Watering schedule generator
def generate_watering_schedule(plant_type, start_date=None):
    if start_date is None:
        start_date = datetime.datetime.now().date()
    
    if plant_type not in plant_data:
        return []
    
    watering_freq = plant_data[plant_type]["water"]
    
    if "2-3 weeks" in watering_freq:
        days_between = 18  # Average of 2-3 weeks
    elif "3-4 weeks" in watering_freq:
        days_between = 24  # Average of 3-4 weeks
    elif "every 2 weeks" in watering_freq or "biweekly" in watering_freq.lower():
        days_between = 14
    elif "weekly" in watering_freq.lower():
        days_between = 7
    elif "soil is completely dry" in watering_freq or "infrequent" in watering_freq.lower():
        days_between = 14  # Default for "check soil" instructions
    else:
        days_between = 3  # Default for frequent watering
    
    # Generate next 5 watering dates
    schedule = []
    for i in range(5):
        next_date = start_date + datetime.timedelta(days=(i * days_between))
        schedule.append(next_date.strftime("%A, %B %d, %Y"))
    
    return schedule

# Function to create a plant image placeholder
def get_image_placeholder(width=600, height=400, text="Plant Image"):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.set_facecolor("#e8f5e9")
    ax.text(0.5, 0.5, text, horizontalalignment='center', verticalalignment='center', fontsize=20)
    ax.axis('off')
    
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches='tight')
    buf.seek(0)
    return buf

# Function to display plant info card
def display_plant_card(plant_type):
    plant = plant_data[plant_type]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Use a placeholder image (in a real app, you would use actual images)
        st.image("/api/placeholder/600/400", caption=f"{plant_type}", use_column_width=True)
    
    with col2:
        st.subheader(plant_type)
        st.write(plant["description"])
        
        # Create two columns for plant details
        detail_col1, detail_col2 = st.columns(2)
        
        with detail_col1:
            st.markdown(f"**Watering**: {plant['water']}")
            st.markdown(f"**Sunlight**: {plant['sunlight']}")
            st.markdown(f"**Soil**: {plant['soil']}")
        
        with detail_col2:
            st.markdown(f"**Humidity**: {plant['humidity']}")
            st.markdown(f"**Temperature**: {plant['temperature']}")
            st.markdown(f"**Difficulty**: {plant['difficulty']}")
    
    # Expandable care instructions
    with st.expander("Detailed Care Instructions"):
        care_tabs = st.tabs(["Watering", "Light", "Soil & Fertilizer", "Common Problems"])
        
        with care_tabs[0]:
            st.markdown(f"### Watering Tips for {plant_type}")
            st.write(f"{plant['water']}")
            st.write("Signs of overwatering include yellowing leaves, soft or mushy stems, and mold on the soil surface.")
            st.write("Signs of underwatering include wilting, dry soil pulling away from the pot edges, and crispy brown leaf edges.")
        
        with care_tabs[1]:
            st.markdown(f"### Light Requirements for {plant_type}")
            st.write(f"{plant['sunlight']}")
            st.write("Too much light can cause leaf scorching and washed-out color.")
            st.write("Insufficient light leads to leggy growth, small leaves, and poor flowering.")
        
        with care_tabs[2]:
            st.markdown(f"### Soil & Fertilizer for {plant_type}")
            st.write(f"**Recommended soil**: {plant['soil']}")
            if "succulent" in plant_type.lower() or "cacti" in plant_type.lower():
                st.write("Fertilize sparingly - once in spring and once in summer with a diluted cactus fertilizer.")
            elif "tropical" in plant_type.lower():
                st.write("Fertilize monthly during growing season with a balanced houseplant fertilizer.")
            else:
                st.write("Fertilize every 4-6 weeks during growing season with a balanced houseplant fertilizer.")
        
        with care_tabs[3]:
            st.markdown(f"### Common Problems with {plant_type}")
            st.write("**Pests**: Check regularly for spider mites, mealybugs, and scale insects.")
            st.write("**Diseases**: Watch for signs of root rot, powdery mildew, or leaf spot diseases.")
            st.write("**Environmental Issues**: Monitor for signs of improper light, temperature, or humidity.")
    
    # Plant-specific tips
    st.markdown("### Plant-Specific Tips")
    for tip in plant["tips"]:
        st.markdown(f"• {tip}")
    
    st.markdown("---")

# App title and introduction
st.markdown("<h1 class='main-header'>Taking Care of Plants</h1>", unsafe_allow_html=True)
st.markdown("<h2 class='sub-header'>Your Personal Plant Care Assistant</h2>", unsafe_allow_html=True)

st.write("""
Welcome to your personal plant care assistant! Whether you're a beginner or experienced plant parent, 
this app will help you learn how to care for different types of plants and keep track of your plant care routine.
Select your plant types and preferences in the sidebar to get started!
""")

# Sidebar filters
st.sidebar.title("Find Your Plant")

# Plant type selection
selected_plant_types = st.sidebar.multiselect(
    "Select Plant Types",
    options=list(plant_data.keys()),
    default=["Succulents"]
)

# Sunlight preference filter
sunlight_options = ["Low Light", "Medium Light", "Bright Indirect", "Direct Sunlight"]
selected_sunlight = st.sidebar.select_slider(
    "Sunlight Availability",
    options=sunlight_options,
    value="Medium Light"
)

# Watering frequency filter
watering_options = ["Infrequent (1-2 times/month)", "Average (weekly)", "Frequent (2-3 times/week)"]
selected_watering = st.sidebar.radio(
    "Preferred Watering Frequency",
    options=watering_options
)

# Care difficulty level
difficulty_level = st.sidebar.slider(
    "Care Difficulty Level",
    min_value=1, max_value=5, value=3,
    help="1 = Very Easy, 5 = Expert Level"
)

# Main content
st.markdown("## Your Selected Plants")

if not selected_plant_types:
    st.info("Please select at least one plant type from the sidebar to see care information.")
else:
    for plant_type in selected_plant_types:
        display_plant_card(plant_type)

# Tips & Reminders Section
st.markdown("## Daily Plant Care Tip")
with st.container():
    st.markdown(f"<div class='tip-box'><b>💡 TIP OF THE DAY:</b> {random.choice(daily_tips)}</div>", unsafe_allow_html=True)

# Watering Reminder Schedule
st.markdown("## Watering Reminder Schedule")
reminder_plant = st.selectbox(
    "Select a plant to create a watering schedule",
    options=["Select a plant..."] + list(plant_data.keys())
)

if reminder_plant != "Select a plant...":
    watering_dates = generate_watering_schedule(reminder_plant)
    
    st.markdown(f"### Watering Schedule for your {reminder_plant}")
    st.write(f"Based on the recommended watering frequency for {reminder_plant}:")
    
    for i, date in enumerate(watering_dates):
        st.markdown(f"**Watering #{i+1}:** {date}")
    
    st.info("💡 Remember to always check soil moisture before watering - these are just guidelines!")

# Bonus Features
st.markdown("## Bonus Features")

# 1. Plant of the Day
with st.container():
    st.markdown("<div class='plant-card'>", unsafe_allow_html=True)
    st.subheader("🌟 Plant of the Day")
    
    # Randomly select a plant for Plant of the Day
    plant_of_day = random.choice(list(plant_data.keys()))
    st.write(f"**{plant_of_day}**")
    
    # Fun fact about the plant
    fun_facts = {
        "Succulents": "Some succulents can go up to 2 years without water in their natural habitat!",
        "Ferns": "Ferns are one of the oldest groups of plants on Earth, dating back more than 360 million years.",
        "Herbs": "Basil releases more flavor when slightly bruised before use in cooking.",
        "Flowering Plants": "The titan arum produces the world's largest flower cluster and smells like rotting flesh!",
        "Tropical Plants": "Many tropical houseplants are actually epiphytes, growing on trees rather than in soil in their native habitats.",
        "Cacti": "The saguaro cactus can live up to 200 years and grow over 40 feet tall!"
    }
    
    st.write(f"**Fun Fact:** {fun_facts[plant_of_day]}")
    st.markdown("</div>", unsafe_allow_html=True)

# 2. Upload your plant image
st.subheader("Upload Your Plant")
st.write("Upload an image of your plant for identification or to keep a visual record.")
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Your uploaded plant", use_column_width=True)
    st.success("Image uploaded successfully! In a future version, we could use machine learning to help identify your plant.")

# 3. Data Visualization
st.subheader("Plant Collection Statistics")

if selected_plant_types:
    # Create data for visualization based on selected plants
    difficulty_ratings = {
        "Very Easy": 1,
        "Easy": 2,
        "Moderate": 3,
        "Moderate to Hard": 4,
        "Hard": 5
    }
    
    plant_stats = []
    for plant in selected_plant_types:
        difficulty_text = plant_data[plant]["difficulty"]
        # Convert text difficulty to numeric if possible
        if difficulty_text in difficulty_ratings:
            difficulty = difficulty_ratings[difficulty_text]
        else:
            # Default value if not found
            difficulty = 3
        
        plant_stats.append({
            "Plant": plant,
            "Difficulty": difficulty
        })
    
    df = pd.DataFrame(plant_stats)
    
    # Create graphs
    col1, col2 = st.columns(2)
    
    with col1:
        # Pie chart of selected plant types
        fig, ax = plt.subplots(figsize=(8, 8))
        plt.pie([1] * len(selected_plant_types), labels=selected_plant_types, autopct='%1.1f%%',
                shadow=True, startangle=90)
        plt.axis('equal')
        plt.title('Your Plant Collection')
        st.pyplot(fig)
    
    with col2:
        # Bar chart of plant difficulty levels
        fig, ax = plt.subplots(figsize=(8, 8))
        colors = ['#8bc34a', '#9ccc65', '#aed581', '#c5e1a5', '#dcedc8']
        ax.bar(df['Plant'], df['Difficulty'], color=colors[:len(df)])
        plt.xticks(rotation=45, ha='right')
        plt.title('Plant Care Difficulty Ratings')
        plt.ylim(0, 5)
        st.pyplot(fig)
else:
    st.info("Select plants in the sidebar to see statistics about your collection.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center">
    <p>Created with 💚 for plant lovers everywhere</p>
    <p>© 2025 Plant Care Assistant</p>
</div>
""", unsafe_allow_html=True)
