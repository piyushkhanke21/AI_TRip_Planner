import streamlit as st
import requests
import datetime
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Configuration
BASE_URL = "http://localhost:8000"

# Simple Colorful Font Theme
st.markdown("""
<style>
    h1 { color: #FF0000 !important; font-weight: 700 !important; }
    h2 { color: #000000 !important; font-weight: 700 !important; }
    h3 { color: #90EE90 !important; font-weight: 700 !important; }
    h4 { color: #FFA500 !important; font-weight: 700 !important; }
    h5 { color: #0000FF !important; font-weight: 700 !important; }
    h6 { color: #FF0000 !important; font-weight: 700 !important; }
    .stButton > button { background: #3B82F6 !important; color: white !important; }
    .stMetric { background: white !important; border: 1px solid #E1E4E8 !important; }
    .stTabs [data-baseweb="tab-list"] { background: white !important; }
    .stTabs [aria-selected="true"] { background: #3B82F6 !important; color: white !important; }
    .stTextInput > div > div > input { border: 1px solid #D1D5DB !important; }
    .stSelectbox > div > div > select { border: 1px solid #D1D5DB !important; }
</style>
""", unsafe_allow_html=True)

# Page Configuration
st.set_page_config(
    page_title="AI Travel Planner - Professional Dashboard",
    page_icon=" luxury",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State
if "trips" not in st.session_state:
    st.session_state.trips = []
if "weather_cache" not in st.session_state:
    st.session_state.weather_cache = {}

# Professional Header - Support Team Style
st.markdown("""
<div class="dashboard-header">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
            <h1 style="color: #1F2937; margin: 0; font-size: 2em; font-weight: 700;"> KP AI Travel Planner Dashboard</h1>
            <p style="color: #6B7280; margin: 5px 0 0 0; font-size: 0.9em;">Last updated: """ + datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S') + """</p>
        </div>
        <div style="text-align: right;">
            <p style="color: #6B7280; margin: 0; font-size: 0.9em;">Dashboard Overview</p>
            <p style="color: #374151; margin: 0; font-weight: 600;">Travel Analytics</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Sidebar with User Profile
with st.sidebar:
    st.markdown("""
    <div style="background: #FFFFFF; border: 1px solid #E1E4E8; border-radius: 8px; padding: 20px; margin-bottom: 20px; text-align: center;">
        <h3 style="color: #1F2937; margin: 0;"> luxury Traveler</h3>
        <p style="color: #6B7280; margin: 5px 0;">Premium Member</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick Stats
    st.markdown("### Quick Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Trips", len(st.session_state.trips), " luxury")
    with col2:
        st.metric("Places", len(set(trip.get('destination', '') for trip in st.session_state.trips)), " luxury")
    
    st.metric("Total Budget", f"${sum(trip.get('budget', 0) for trip in st.session_state.trips):,}", " luxury")
    
    st.markdown("---")
    st.markdown("### Quick Actions")
    if st.button(" luxury New Trip", use_container_width=True):
        st.session_state.selected_tab = 0
    if st.button(" luxury My Trips", use_container_width=True):
        st.session_state.selected_tab = 1
    if st.button(" luxury Weather", use_container_width=True):
        st.session_state.selected_tab = 2

# Key Metrics Row - Support Team Style
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown('<h4 style="color: #6B7280; margin: 0 0 10px 0; font-size: 0.9em;">Total Trips</h4>', unsafe_allow_html=True)
    st.markdown(f'<h2 style="color: #1F2937; margin: 0; font-size: 2em; font-weight: 700;">{len(st.session_state.trips)}</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color: #6B7280; margin: 5px 0 0 0; font-size: 0.8em;">All time</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown('<h4 style="color: #6B7280; margin: 0 0 10px 0; font-size: 0.9em;">Completed</h4>', unsafe_allow_html=True)
    completed_trips = len([t for t in st.session_state.trips if t.get('status') == 'completed'])
    st.markdown(f'<h2 style="color: #10B981; margin: 0; font-size: 2em; font-weight: 700;">{completed_trips}</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color: #6B7280; margin: 5px 0 0 0; font-size: 0.8em;">Successfully completed</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown('<h4 style="color: #6B7280; margin: 0 0 10px 0; font-size: 0.9em;">Pending</h4>', unsafe_allow_html=True)
    pending_trips = len([t for t in st.session_state.trips if t.get('status') != 'completed'])
    st.markdown(f'<h2 style="color: #F59E0B; margin: 0; font-size: 2em; font-weight: 700;">{pending_trips}</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color: #6B7280; margin: 5px 0 0 0; font-size: 0.8em;">Awaiting completion</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.markdown('<h4 style="color: #6B7280; margin: 0 0 10px 0; font-size: 0.9em;">Avg. Budget</h4>', unsafe_allow_html=True)
    avg_budget = sum(trip.get('budget', 0) for trip in st.session_state.trips) / len(st.session_state.trips) if st.session_state.trips else 0
    st.markdown(f'<h2 style="color: #3B82F6; margin: 0; font-size: 2em; font-weight: 700;">${avg_budget:,.0f}</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color: #6B7280; margin: 5px 0 0 0; font-size: 0.8em;">Per person</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Main Dashboard with Tabs
tab1, tab2, tab3, tab4 = st.tabs([" Plan Trip", " My Trips", " Weather", " Analytics"])

# Tab 1: Trip Planning
with tab1:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #1F2937; margin: 0 0 20px 0;">Plan Your Perfect Journey</h3>', unsafe_allow_html=True)
    
    with st.form("trip_planning_form"):
        col1, col2 = st.columns([2, 1])
        
        with col1:
            destination = st.text_input(
                "Where do you want to go?",
                placeholder="e.g., Bali, Paris, Tokyo...",
                key="destination"
            )
        
        with col2:
            duration = st.number_input("Duration (days)", min_value=1, max_value=30, value=5, key="duration")
        
        col3, col4 = st.columns(2)
        with col3:
            budget = st.number_input("Budget per person ($)", min_value=100, max_value=50000, value=2000, key="budget")
        with col4:
            travelers = st.number_input("Travelers", min_value=1, max_value=20, value=2, key="travelers")
        
        trip_type = st.selectbox(
            "Trip Type",
            ["Adventure & Sports", "Relaxation & Wellness", "Cultural & Heritage", 
             "Nature & Wildlife", "Food & Cuisine", "Family Friendly", "Business"],
            key="trip_type"
        )
        
        special_requests = st.text_area(
            "Special Requests",
            placeholder="Tell us about your preferences, dietary requirements, accessibility needs...",
            key="special_requests"
        )
        
        submit_button = st.form_submit_button("Generate AI Travel Plan", use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Handle Form Submission
    if submit_button and destination:
        try:
            with st.spinner("AI is creating your perfect travel plan..."):
                user_input = f"Plan a trip to {destination} for {duration} days with budget ${budget} per person for {travelers} travelers. Trip type: {trip_type}."
                if special_requests:
                    user_input += f" Special requests: {special_requests}"
                
                payload = {"question": user_input}
                response = requests.post(f"{BASE_URL}/query", json=payload, timeout=120)
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer returned.")
                    
                    trip_data = {
                        "id": len(st.session_state.trips) + 1,
                        "destination": destination,
                        "duration": duration,
                        "budget": budget,
                        "travelers": travelers,
                        "trip_type": trip_type,
                        "special_requests": special_requests,
                        "plan": answer,
                        "created_at": datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                        "status": "pending"
                    }
                    st.session_state.trips.append(trip_data)
                    
                    st.success("Travel plan generated successfully!")
                    st.markdown(answer)
                else:
                    st.error("Backend Error: Unable to generate travel plan")
        
        except requests.exceptions.ConnectionError:
            st.error("""
            <div style="padding: 20px; background: #F8D7DA; border-radius: 8px; border: 1px solid #F5C6CB;">
                <h4 style="color: #721C24; margin: 0 0 10px 0;">Connection Error</h4>
                <p style="color: #721C24; margin: 0;">Please start the backend server:</p>
                <code style="background: #F8F9FA; padding: 5px 10px; border-radius: 4px; color: #721C24;">uv run uvicorn main:app --reload --port 8000</code>
            </div>
            """, unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Tab 2: My Trips
with tab2:
    st.markdown('<div class="data-table">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #1F2937; margin: 0 0 20px 0;">Your Travel History</h3>', unsafe_allow_html=True)
    
    if st.session_state.trips:
        # Create DataFrame for display
        df_data = []
        for trip in st.session_state.trips:
            df_data.append({
                "ID": trip['id'],
                "Destination": trip['destination'],
                "Duration": f"{trip['duration']} days",
                "Budget": f"${trip['budget']:,}",
                "Travelers": trip['travelers'],
                "Type": trip['trip_type'],
                "Status": "Completed" if trip.get('status') == 'completed' else "Pending",
                "Created": trip['created_at']
            })
        
        df = pd.DataFrame(df_data)
        st.dataframe(df, use_container_width=True)
    else:
        st.markdown("""
        <div style="text-align: center; padding: 50px; background: #F8F9FA; border-radius: 8px;">
            <h4 style="color: #6B7280;">No trips planned yet!</h4>
            <p style="color: #9CA3AF;">Start by planning your first AI-powered travel adventure.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Tab 3: Weather
with tab3:
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #1F2937; margin: 0 0 20px 0;">Weather Dashboard</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        weather_city = st.text_input("Enter City", placeholder="e.g., London, Tokyo...")
        if st.button("Get Weather", use_container_width=True):
            if weather_city:
                weather_data = {
                    "city": weather_city,
                    "temperature": 22,
                    "condition": "Partly Cloudy",
                    "humidity": 65,
                    "wind": 15
                }
                st.session_state.weather_cache[weather_city] = weather_data
    
    with col2:
        if st.session_state.weather_cache:
            for city, data in st.session_state.weather_cache.items():
                st.markdown(f"**{data['city']}**")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Temp", f"{data['temperature']}°C")
                with col2:
                    st.metric("Condition", data['condition'])
                with col3:
                    st.metric("Humidity", f"{data['humidity']}%")
                with col4:
                    st.metric("Wind", f"{data['wind']} km/h")
                st.markdown("---")
        else:
            st.markdown("""
            <div style="text-align: center; padding: 50px; background: #F8F9FA; border-radius: 8px;">
                <h4 style="color: #6B7280;">Check weather for your destinations</h4>
                <p style="color: #9CA3AF;">Enter a city name to see current weather conditions.</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Tab 4: Analytics
with tab4:
    st.markdown('<h3 style="color: #1F2937; margin: 0 0 20px 0;">Travel Analytics</h3>', unsafe_allow_html=True)
    
    if st.session_state.trips:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.markdown('<h4 style="color: #1F2937; margin: 0 0 15px 0;">Budget Distribution</h4>', unsafe_allow_html=True)
            
            destinations = [trip['destination'] for trip in st.session_state.trips]
            budgets = [trip['budget'] for trip in st.session_state.trips]
            
            fig_budget = px.pie(
                values=budgets,
                names=destinations,
                title="Budget by Destination"
            )
            fig_budget.update_layout(
                paper_bgcolor='#FFFFFF',
                font_color='#374151',
                plot_bgcolor='#FFFFFF'
            )
            st.plotly_chart(fig_budget, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.markdown('<h4 style="color: #1F2937; margin: 0 0 15px 0;">Trip Duration</h4>', unsafe_allow_html=True)
            
            durations = [trip['duration'] for trip in st.session_state.trips]
            fig_duration = px.bar(
                x=destinations,
                y=durations,
                title="Duration by Destination"
            )
            fig_duration.update_layout(
                paper_bgcolor='#FFFFFF',
                font_color='#374151',
                plot_bgcolor='#FFFFFF'
            )
            st.plotly_chart(fig_duration, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="text-align: center; padding: 50px; background: #F8F9FA; border-radius: 8px;">
            <h4 style="color: #6B7280;">No data to analyze yet!</h4>
            <p style="color: #9CA3AF;">Start planning trips to see your travel analytics.</p>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 20px; color: #6B7280;">
    <p>AI Travel Planner - Powered by Advanced AI Technology</p>
    <p style="font-size: 0.9em;">© 2026 All rights reserved | Built with Streamlit & FastAPI</p>
</div>
""", unsafe_allow_html=True)
