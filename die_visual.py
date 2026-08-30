
from die import Die
import plotly.express as px

die1 = Die()
die2 = Die(10)

results = []
for roll_num in range(10000):
    result = die1.roll() + die2.roll()
    results.append(result)

frequencies = []
max_result = die1.num_sides + die2.num_sides
possible_results = range(2, max_result+1)
for value in possible_results:
    frequency = results.count(value)
    frequencies.append(frequency)

title = "Results of rolling two D6 10,000 times"
labels = {"x": "Result", "y": "Frequency of Result"}
fig = px.bar(x=possible_results, y=frequencies, title=title, labels=labels)
fig.update_layout(xaxis_dtick=1)
# fig.show()
fig.write_html('die_visual.html')
