from pyscript import document, display
#Code above links the main.py to the index

def club_info_show(e):
    club_selected = document.getElementById("clubs_selection").value

    # if statement below ensures that the user chose a club in order to display the information
    if not club_selected or club_selected == "":
        display("Please select a club to view information.", target="chosen_club", append=False)
        return


    #listed below are dictionaries with different values assigned to common keys in each variable.
    c_Advisors = {"Marching Band": "Mr. Emilio Alumno",
                    "Glee Club": "Mr. Denver Martin",
                    "Dance Club": "Mr. Alfred Cases",
                    "Math Club": "Mr. Alfred Cases",
                    "Science Club": "Ms. Jameelyn Maramag",
                    "Social Science Club": "Mr. Roberto Lim",
                    "Communications Arts Club": "Ms. Yannis Fernandez",
                    "COCC Club": "SSgt. Jemima David PA (Res)",
                    "Volleyball Varsity": "Mr. Adrian Ruiz",
                    "Basketball Varsity": "Mr. Adrian Ruiz"
                    }

    c_Time = {"Marching Band": "Tuesday and Wednesday 03:00-4:30 PM",
                    "Glee Club": "Monday 03:00- 05:00 PM",
                    "Dance Club": "Tuesday 03:00 - 05:00 PM",
                    "Math Club": "Monday 02:30- 03:00 PM",
                    "Science Club": "Tuesday  03:00 - 04:00 PM",
                    "Social Science Club": "Tuesday 03:00 - 4:00 PM",
                    "Communications Arts Club": "Wednesday 03:00 - 04:00 PM, Friday 03:00 - 04:00 PM",
                    "COCC Club": "Wednesday 02:30 -04:30 PM",
                    "Volleyball Varsity": "Wednesday 03:00 - 04:00 PM",
                    "Basketball Varsity": "Monday 03:00 - 04:00 PM"}
    
    c_Location = {"Marching Band": "Band Room",
                    "Glee Club": "High School Music Room",
                    "Dance Club": "Teatro Preciosa",
                    "Math Club": "Room 404",
                    "Science Club": "Room 404",
                    "Social Science Club": "Room 409",
                    "Communications Arts Club": "Room 406",
                    "COCC Club": "Quadrangle/Teatro Preciosa",
                    "Volleyball Varsity": "Quadrangle",
                    "Basketball Varsity": "Quadrangle"}

    c_desc = {"Marching Band": "For people interested in instruments and performances",
                    "Glee Club": "For people talented in singing and performing on stage",
                    "Dance Club": "For people interested in developing flexibility, technique, and coordination, and performing on-stage",
                    "Math Club": "For people interested in numbers and competitions",
                    "Science Club": "For people interested in hands-on experience with science",
                    "Social Science Club": "For people interested in debates",
                    "Communications Arts Club": "For people interested in hosting, editing, documenting, and performing",
                    "COCC Club": "For disciplined students who want to practcie their leadership skills and team coordination",
                    "Volleyball Varsity": "For people who loves volleyball",
                    "Basketball Varsity": "For people who loves shooting balls in hoops"}

    C_MemberCount = {"Marching Band": "25",
                    "Glee Club": "20",
                    "Dance Club": "25",
                    "Math Club": "12",
                    "Science Club": "18",
                    "Social Science Club": "12",
                    "Communications Arts Club": "20",
                    "COCC Club": "12",
                    "Volleyball Varsity": "20",
                    "Basketball Varsity": "15"}
    
    # the code below is the if-condition, marking all the variables inside the list as category: academic. Variables that are not part of the list are marked as Non-Academic.
    academic_clubs = ["Math Club", "Science Club", "Social Science Club", "Communications Arts Club"]
    category = "Academic" if club_selected in academic_clubs else "Non-Academic"

    # the code below is the template or guide the output will follow through. Variables inside the curly brackets will display the output from the dictionaries I made, depending on what club the user picked.
    chosen_club = f"""
    \nClub: {club_selected}
    \nMeeting time: {c_Time[club_selected]}
    \nLocation: {c_Location[club_selected]}
    \nNumber of members: {C_MemberCount[club_selected]}
    \nAdvisor: {c_Advisors[club_selected]}
    \nCategory: {category}
    \nDescription: {c_desc[club_selected]}
    """
    
    # code below displays the output
    display(chosen_club, target="chosen_club", append=False)
    print(chosen_club)
