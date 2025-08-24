import turtle as t
import pandas as pd

sc = t.Screen()
sc.title("US States Game")
sc.addshape("blank_states_img.gif")
t.shape("blank_states_img.gif")

states_data = pd.read_csv("50_states.csv")
x_cord = states_data["x"]
y_cord = states_data["y"]
states = states_data["state"].tolist()

tim = t.Turtle()
tim.hideturtle()
tim.penup()
states_done = 0
answered = []
while(True):
    if  states_done == len(states):
        print("You Win!!!")
        break
    answer = sc.textinput(f"{states_done}/50 States Done", "Enter a state's name").title()

    if answer == "Exit":
        sc.bye()
        with open("missed_states.csv", "w") as file:
            unanswered = []
            for state in states:
                if state not in answered:
                    unanswered.append(state)

            file.write("\n".join(unanswered))
        break

    if answer in states:
        answered.append(answer)
        x = states_data[states_data.state == answer].x.item()
        y = states_data[states_data.state == answer].y.item()
        tim.goto(x,y)
        tim.pendown()
        tim.write(answer)
        tim.penup()
        states_done +=1

