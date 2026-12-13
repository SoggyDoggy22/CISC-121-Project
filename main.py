# imports nessecary libraries
import tkinter as tk
from tkinter import ttk
import random
import Sorting_Algorithms

# initializes sorter gui window and sets title
root = tk.Tk()
root.title("SortLab - Sorting Visualizer")
root.geometry("1000x700")
root.minsize(750, 550)

# defines the colours used to build the gui
BACKGROUND = "#000000"
GREEN = "#0AAA0A"
PANEL = "#1A1D23"
WHITE = "#FFFFFF"
MUTED = "#7B8EA9"
COMPARE = "#FFBB00"
SWAP = "#00E5FF"
SORTED = "#0AAA0A"

# makes the window colour to black
root.configure(bg=BACKGROUND)

# initializes  global variables used to build the gui
values = []
original_values = []
stepper = None
running = False
finished = False
after_id = None
highlight_indices = []
highlight_kind = "compare"

# creates the header for the gui program
tk.Label(root, text="SORTLAB", font=("Arial", 26, "bold"),
         bg=BACKGROUND, fg=WHITE).pack(pady=(18, 0))
tk.Label(root, text="Interactive Sorting Algorithm Visualizer",
         font=("Arial", 11), bg=BACKGROUND, fg=MUTED).pack(pady=(2, 18))

# sets up the control panel that allows selection between sorts, speed of sort, and number of elements to sort
controls = tk.Frame(root, bg=PANEL, padx=15, pady=12)
controls.pack(fill="x", padx=20, pady=5)

# implements algorithm selection dropdown
tk.Label(controls, text="Algorithm:", bg=PANEL, fg=WHITE).grid(row=0, column=0, padx=5, pady=8)
algorithm = ttk.Combobox(
    controls,

    # accesses sorts from sorting algorithms file
    values=list(Sorting_Algorithms.SORT_GENERATORS),
    state="readonly", width=16
)
algorithm.current(0)
algorithm.grid(row=0, column=1, padx=5, pady=8)

# implements elements slider to determine how much elements should be sorted
tk.Label(controls, text="Elements:", bg=PANEL, fg=WHITE).grid(row=0, column=2, padx=(18, 5), pady=8)

# starts number of elements at 20
number_of_elements = tk.IntVar(value=20)

# implements slider
size_slider = tk.Scale(controls, from_=5, to=100, variable=number_of_elements,
                       orient="horizontal", bg=PANEL, fg=WHITE,
                       troughcolor=WHITE, highlightthickness=0, length=145)
size_slider.grid(row=0, column=3, padx=5, pady=8)

# implements delay slider to determine how fast each element should be sorted
tk.Label(controls, text="Delay (ms):", bg=PANEL, fg=WHITE).grid(row=0, column=4, padx=(15, 5), pady=8)

# starts speed at 100ms
speed = tk.IntVar(value=100)

# implements a slider for speed
speed_slider = tk.Scale(controls, from_=10, to=500, variable=speed,
                        orient="horizontal", bg=PANEL, fg=WHITE,
                        troughcolor=WHITE, highlightthickness=0, length=145)
speed_slider.grid(row=0, column=5, padx=5, pady=8)

# Tells the user when the program is ready to sort
stats = tk.Frame(root, bg=BACKGROUND)
stats.pack(fill="x", padx=20, pady=12)
comparison_count = tk.IntVar(value=0)
write_count = tk.IntVar(value=0)
status_text = tk.StringVar(value="Ready")

# adds comparison counter to tell the user how many comparisons the program has made
tk.Label(stats, text="Comparisons", font=("Arial", 11), bg=BACKGROUND, fg=MUTED).pack(side="left", padx=(10, 5))
tk.Label(stats, textvariable=comparison_count, font=("Arial", 15, "bold"), bg=BACKGROUND, fg=WHITE).pack(side="left", padx=5)

# adds write counter to tell the user how many swaps/checks the program has made
tk.Label(stats, text="Writes", font=("Arial", 11), bg=BACKGROUND, fg=MUTED).pack(side="left", padx=(25, 5))
tk.Label(stats, textvariable=write_count, font=("Arial", 15, "bold"), bg=BACKGROUND, fg=WHITE).pack(side="left", padx=5)
tk.Label(stats, textvariable=status_text, font=("Arial", 11), bg=BACKGROUND, fg=GREEN).pack(side="right", padx=10)

# Sets up a space for the bar visualization
canvas = tk.Canvas(root, bg=PANEL, highlightthickness=0)
canvas.pack(fill="both", expand=True, padx=20, pady=5)

# defines the function that draws the bars to the visualiser
def draw_bars():

    # clears all previous bars
    canvas.delete("all")

    # if the value given is 0, return
    if len(values) == 0:
        return

    # defines the maximum height and width of the bar visualization
    width = canvas.winfo_width()
    height = canvas.winfo_height()

    # if the canvas is 1x1 before the window has loaded, return
    if width <= 1 or height <= 1:
        return

    # finds the biggest value in the list
    biggest = max(values)

    # determines how wide each bar is based on the amount of values
    bar_width = width / len(values)

    # sets the space between the bars
    gap = bar_width * 0.15
    if gap > 3:
        gap = 3

    # for each bar, draw the bar based on the maximum height, width, number of bars, and biggest value
    for i in range(len(values)):
        x1 = i * bar_width + gap
        x2 = (i + 1) * bar_width - gap
        bar_height = (values[i] / biggest) * (height - 35)  # leaves room for the numbers
        y1 = height - bar_height
        y2 = height - 5

        # picks the colour of the bar based on whether it is being compared, swapped, or sorted
        if i in highlight_indices:
            if highlight_kind == "compare":
                color = COMPARE
            else:
                color = SWAP
        elif finished:
            color = SORTED
        else:
            color = WHITE

        # creates the bar rectangle
        canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")

        # only shows the numbers if there are 25 bars or less so they fit
        if len(values) <= 25:
            text_y = y1 - 10
            if text_y < 10:
                text_y = 10
            canvas.create_text((x1 + x2) / 2, text_y, text=str(values[i]), fill=WHITE, font=("Arial", 8))

# gets the list of sorts from the sorting algorithms file
SORT_GENERATORS = Sorting_Algorithms.SORT_GENERATORS


# defines the function that cancels the next step of the animation
def cancel_scheduled_step():

    # imports global variables
    global after_id

    if after_id != None:
        root.after_cancel(after_id)
        after_id = None


# defines the function that changes the button between start and pause
def set_play_button(paused=True):
    # one button for both start and pause
    if paused:
        start_pause_button.config(text="Start")
    else:
        start_pause_button.config(text="Pause")


# defines the function that sets the comparison and write counters back to 0
def reset_counters():
    comparison_count.set(0)
    write_count.set(0)


# defines the function that makes a new list of random values
def randomize():

    # imports global variables
    global values, original_values, stepper, finished, highlight_indices

    # stops the animation from running
    stop_animation()

    values = []

    # adds random numbers from 5 to 100 until the list has the chosen number of elements
    for i in range(number_of_elements.get()):
        values.append(random.randint(5, 100))

    # saves a copy of the list so it can be restarted
    original_values = values.copy()
    stepper = None
    finished = False
    highlight_indices = []

    # resets counters
    reset_counters()

    # sets status of the program back to ready
    status_text.set("Ready")

    # draws the bars of the list
    draw_bars()


# defines the function that puts the list back to how it was before sorting
def restart():

    # imports global variables
    global values, stepper, finished, highlight_indices
    stop_animation()
    values = original_values.copy()
    stepper = None
    finished = False
    highlight_indices = []

    # resets counters
    reset_counters()
    
    # sets status of the program back to ready
    status_text.set("Ready")
    
    # draws the bars of the list
    draw_bars()


# defines the function that stops the animation
def stop_animation():

    # imports global variables
    global running
    running = False
    cancel_scheduled_step()
    set_play_button(True)


# defines the function that gets the chosen sort ready
def prepare_sort():

    # imports global variables
    global stepper, finished

    # only starts a new sort if there isn't one already going
    if stepper == None or finished:
        stepper = SORT_GENERATORS[algorithm.get()](values)
        finished = False
        reset_counters()

        # sets the the sorting status to sorting...
        status_text.set("Sorting...")


# defines the function that does one step of the sort
def perform_step():

    # imports global variables
    global finished, highlight_indices, highlight_kind

    # if the sorting is finished, stop the animation and return False
    if finished:
        stop_animation()
        return False

    # prepares the program for sorring
    prepare_sort()

    # gets the next step from the sort
    try:
        kind, indices, comparisons, writes = next(stepper)
    except StopIteration:
        # if there are no more steps, the list is sorted
        finished = True
        highlight_indices = []

        # draws the bars
        draw_bars()

        # sets the status of the sorting to finished
        status_text.set("Finished")
        stop_animation()
        return False

    # updates the counters and highlights the bars used in this step
    comparison_count.set(comparison_count.get() + comparisons)
    write_count.set(write_count.get() + writes)
    highlight_indices = list(indices)
    highlight_kind = kind
    draw_bars()
    return True


# defines the function that keeps running steps to animate the sort
def animate_step():

    # imports global variables
    global after_id
    after_id = None

    # only does another step if the sort is still running
    if running:
        worked = perform_step()
        if worked and running:
            # calls itself again after the delay chosen on the slider
            after_id = root.after(speed.get(), animate_step)


# defines the function for when the start/pause button is pressed
def toggle_start_pause():

    # imports global variables
    global running

    # if the sort is running, pause it, otherwise start it
    if running:
        running = False
        cancel_scheduled_step()
        set_play_button(True)
        status_text.set("Paused")
    else:
        if finished:
            restart()  # sorts the same list again
        running = True
        set_play_button(False)
        status_text.set("Sorting...")
        animate_step()


# defines the function that does one step when the step button is pressed
def single_step():
    # doesn't allow stepping while it is already animating or finished
    if running == False and finished == False:
        perform_step()

        # if the program isnt finished sorting and the program stops, set the sorting status to paused
        if finished == False:
            status_text.set("Paused")


# defines the function that resets the sort when a different algorithm is picked
def controls_changed(*args):
    # keeps the same list so the algorithms can be compared
    restart()

# defines the frame for the buttons, sets the colour to background
buttons = tk.Frame(root, bg=BACKGROUND)
buttons.pack(pady=15)

# sets up the start/pause button
start_pause_button = tk.Button(buttons, text="Start", command=toggle_start_pause,
                               bg=WHITE, fg=PANEL, font=("Arial", 11, "bold"), width=12)
start_pause_button.pack(side="left", padx=5)

# sets up a step button form manual user sorting input
tk.Button(buttons, text="Step", command=single_step, bg=GREEN, fg=PANEL,
          font=("Arial", 11, "bold"), width=12).pack(side="left", padx=5)

# sets up a randomize button to randomize the number of elements to different values
tk.Button(buttons, text="Randomize", command=randomize, bg=WHITE, fg=BACKGROUND,
          font=("Arial", 11, "bold"), width=12).pack(side="left", padx=5)

# sets up a restart button to reset the sorted list to the unsorted list
tk.Button(buttons, text="Restart", command=restart, bg=PANEL, fg=WHITE,
          font=("Arial", 11), width=12).pack(side="left", padx=5)

# determines the sorting algorithm used for sorting the bars
algorithm.bind("<<ComboboxSelected>>", controls_changed)
canvas.bind("<Configure>", lambda _event: draw_bars())

# moving the elements slider builds a new list of that size right away
size_slider.config(command=lambda size: int(size) != len(values) and randomize())

# randomizes the initial list
randomize()
root.mainloop()