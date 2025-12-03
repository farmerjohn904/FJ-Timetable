
import pandas as pd
import dash
from dash import dcc, html
import plotly.express as px

# Load data
schedule_df = pd.read_excel('optimized_schedule.xlsx', sheet_name='Optimized_Schedule', engine='openpyxl')
schedule_df['Start_Time'] = pd.to_datetime(schedule_df['Start_Time']).dt.strftime('%H:%M')
schedule_df['End_Time'] = pd.to_datetime(schedule_df['End_Time']).dt.strftime('%H:%M')

# Initialize Dash app
app = dash.Dash(__name__)

# Dropdown options
staff_options = [{'label': staff, 'value': staff} for staff in schedule_df['Assigned_Staff'].unique()]
day_options = [{'label': day, 'value': day} for day in schedule_df['Day'].unique()]

app.layout = html.Div([
    html.H1('Interactive Timetable Dashboard'),
    html.Div([
        html.Label('Select Staff:'),
        dcc.Dropdown(id='staff-dropdown', options=staff_options, value=staff_options[0]['value']),
        html.Label('Select Day (optional):'),
        dcc.Dropdown(id='day-dropdown', options=[{'label': 'All Days', 'value': 'All'}] + day_options, value='All')
    ], style={'width': '40%', 'display': 'inline-block'}),
    dcc.Graph(id='timetable-graph')
])

@app.callback(
    dash.dependencies.Output('timetable-graph', 'figure'),
    [dash.dependencies.Input('staff-dropdown', 'value'),
     dash.dependencies.Input('day-dropdown', 'value')]
)
def update_graph(selected_staff, selected_day):
    if selected_day == 'All':
        filtered_df = schedule_df[schedule_df['Assigned_Staff'] == selected_staff]
    else:
        filtered_df = schedule_df[(schedule_df['Assigned_Staff'] == selected_staff) & (schedule_df['Day'] == selected_day)]

    fig = px.timeline(
        filtered_df,
        x_start='Start_Time',
        x_end='End_Time',
        y='Day',
        color='Type',
        text='Program',
        title=f'Timetable for {selected_staff}' + ('' if selected_day == 'All' else f' on {selected_day}'),
        labels={'Day': 'Day of Week', 'Start_Time': 'Start', 'End_Time': 'End', 'Type': 'Session Type'}
    )
    fig.update_yaxes(categoryorder='array', categoryarray=['Monday','Tuesday','Wednesday','Thursday','Friday'])
    fig.update_layout(title_font_size=20, xaxis_title='Time', yaxis_title='Day', legend_title='Type')
    return fig

if __name__ == '__main__':
    app.run_server(debug=True)
