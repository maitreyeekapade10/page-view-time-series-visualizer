import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Import data
df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    index_col='date',
    parse_dates=True
)

# Clean data
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


def draw_line_plot():

    # Copy data
    df_line = df.copy()

    # Create figure
    fig, ax = plt.subplots(figsize=(15, 5))

    ax.plot(
        df_line.index,
        df_line['value']
    )

    ax.set_title(
        'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
    )

    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    fig.savefig('line_plot.png')

    return fig


def draw_bar_plot():

    # Copy data
    df_bar = df.copy()

    # Extract year/month
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()

    # Correct month order
    month_order = [
        'January',
        'February',
        'March',
        'April',
        'May',
        'June',
        'July',
        'August',
        'September',
        'October',
        'November',
        'December'
    ]

    # Group data
    df_bar = (
        df_bar
        .groupby(
            ['year', 'month']
        )['value']
        .mean()
        .unstack()
    )

    df_bar = df_bar[month_order]

    # Plot
    fig = df_bar.plot(
        kind='bar',
        figsize=(10,8)
    ).figure

    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(
        title='Months'
    )

    fig.savefig('bar_plot.png')

    return fig


def draw_box_plot():

    # Prepare data
    df_box = df.copy()

    df_box['year'] = df_box.index.year

    df_box['month'] = (
        df_box.index.strftime('%b')
    )

    month_order = [
        'Jan',
        'Feb',
        'Mar',
        'Apr',
        'May',
        'Jun',
        'Jul',
        'Aug',
        'Sep',
        'Oct',
        'Nov',
        'Dec'
    ]

    # Create plots
    fig, axes = plt.subplots(
        1,
        2,
        figsize=(20,8)
    )

    sns.boxplot(
        x='year',
        y='value',
        data=df_box,
        ax=axes[0]
    )

    axes[0].set_title(
        'Year-wise Box Plot (Trend)'
    )

    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')


    sns.boxplot(
        x='month',
        y='value',
        data=df_box,
        order=month_order,
        ax=axes[1]
    )

    axes[1].set_title(
        'Month-wise Box Plot (Seasonality)'
    )

    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    fig.savefig(
        'box_plot.png'
    )

    return fig