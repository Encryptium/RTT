# **RTT Software**

Developed for a science far project for the purpose of measuring human reaction time based on environmental situations. Information on the Use for Experimentation

# **Client // Interface**

Documentation for Client Side

**Client Sign-In Process**

Upon the first visit to the RTT Web UI, the client will see a sign-in page. The page contains a form with three fields: Test ID, Full Name, and Trial.

For the first trial, the client should select W for the last input field. Subsequent trials will follow the list order. You should repeat this process for W, R, G, B, and O.


| **Script (for first trial only):** |
| --- |
| "Please enter the provided four-character test ID in the first field. After doing so, enter your full name in the second field. Finally, click the last field. You should see a list of letters: W, R, G, B, O. Click W." |

or

| **Script (for subsequent trials):** |
| --- |
| "Please enter the provided four-character test ID in the first field. After doing so, enter your full name in the second field. Finally, click the last field. You should see a list of letters: W, R, G, B, O. Click [trial letter: R, G, B, or O]." |

then

| **Script (after information is entered):** |
| --- |
| "Now click the `Begin` button. You should now see a black background with the text: `Instructions` in the center. Do not click anything else until told to. " |
| Make sure the client doesn't proceed. |
| "You will be participating in a reaction time test. As soon as the test begins, you will be shown a black screen with the repetition number in the center. Once the screen turns white, click the trackpad as fast as possible. A `Next Round` button will display. Once you are ready to move on, click the button. You will repeat this 10 times for this trial. You may now begin by clicking anywhere on the screen." |
 

# **Proctor // Interface**

Monitoring the Client's Status and Progress

**Proctor Dashboard**

The proctor dashboard displays all current and past client sessions. Each session will be displayed as a card. The card contains several pieces of information. The first line, in the largest text, is the test ID. On the second line, the current trial letter is displayed with the latest result from the client, separated by a dot operator.

On the bottom of each card is a colored box displaying the session's status. All the information mentioned previously only applies to the green sessions that are online. However, if the box is blue and is displaying `Saved,` the session is currently not active, and all collected information has been logged.

**Download Data** To download all the data collected, click the white `Export all data` button in the bottom right corner. To download the data of a single participant, click the `Saved` status indicator on the desired participant session card. Both will be downloaded as a CSV file.

**Debug Mode** To activate the debugging mode, click the checkbox in the upper left corner. The debugging mode displays all stored values (rounded) for each participant session on their respective cards. It also enables CSS format debugging and displays the user client across the bottom of the dashboard.


# **Troubleshoot // Error Translation**

What to do in case of errors

**Error Code Table**

Here is what each error code signifies:

| Error Code | Definition |
| --- | --- |
| 0x0 | Client Disconnect |
| 1x0 | Proctor Disconnect |

**0x0 -** Contact the developer immediately to have the server restarted.

**1x0 -** Contact the developer immediately to have the server restarted.

| **Note:** |
| --- |
| In both cases, the proctor must restart any ongoing session with clients. |


**Documentation** | RTT Tool | _32290_
