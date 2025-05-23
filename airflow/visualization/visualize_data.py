import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import os

def load_latest_data():
    """Load the most recent data file"""
    data_dir = os.path.join(os.path.dirname(__file__), "..", "..", "data")
    files = [f for f in os.listdir(data_dir) if f.endswith('.csv')]
    if not files:
        return None
    
    latest_file = max(files)
    return pd.read_csv(os.path.join(data_dir, latest_file))

def create_visualizations():
    """Crée des visualisations interactives pour Reddit Analytics Pipeline."""
    df = load_latest_data()
    if df is None:
        print("No data files found!")
        return
    
    # Convert created_utc to datetime
    df['created_utc'] = pd.to_datetime(df['created_utc'])
    
    # Create output directory for visualizations
    output_dir = os.path.join(os.path.dirname(__file__), "..", "..", "visualizations")
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Posts Over Time
    fig1 = px.histogram(df, x='created_utc', 
                       title='Posts Over Time',
                       labels={'created_utc': 'Time', 'count': 'Number of Posts'})
    fig1.write_html(os.path.join(output_dir, 'posts_over_time.html'))
    
    # 2. Top Posts by Score
    fig2 = px.bar(df.nlargest(10, 'score'), 
                 x='title', y='score',
                 title='Top 10 Posts by Score',
                 labels={'title': 'Post Title', 'score': 'Score'})
    fig2.write_html(os.path.join(output_dir, 'top_posts.html'))
    
    # 3. Comments vs Score
    fig3 = px.scatter(df, x='score', y='num_comments',
                     title='Comments vs Score',
                     labels={'score': 'Score', 'num_comments': 'Number of Comments'})
    fig3.write_html(os.path.join(output_dir, 'comments_vs_score.html'))
    
    # 4. Upvote Ratio Distribution
    fig4 = px.histogram(df, x='upvote_ratio',
                       title='Upvote Ratio Distribution',
                       labels={'upvote_ratio': 'Upvote Ratio'})
    fig4.write_html(os.path.join(output_dir, 'upvote_ratio.html'))
    
    print(f"Visualizations saved in {output_dir}")

if __name__ == "__main__":
    create_visualizations() 