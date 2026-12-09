# Evidence sheets: llama3.1-8b, prompt `definition+summary`, dev slice

One section per error. Code each one with the codebook (codebook.md).

## LL-K01: false link kept

- Project: iTrust. Requirement `UC3S1`, code file `AuthDAO` (retrieval rank 4 of 20; 13,791 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (1): `ResetPasswordAction`
- Other requirements this code file is linked to in the gold standard (32): `UC10E1`, `UC10E2`, `UC10S1`, `UC11E1`, `UC11E2`, `UC13`, `UC13E1`, `UC19E1`, `UC19E2`, `UC1S1`, `UC21E1`, `UC21E2`, `UC23E1`, `UC23E2`, `UC23S1` ...
- Verification: 5 claims, share of supported claims 0.60 (kept if at least 0.2)

**Requirement text**

```text
If the security question/answer has been set (it is not null) [E2], present security question and obtain answer.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class AuthDAO  // AuthDAO is for anything that has to do with authentication.
  field public static final long LOGIN_TIMEOUT = 15 * 60 * 1000
  field private DAOFactory factory
  constructor public AuthDAO(DAOFactory factory)  // The typical constructor.
  method public String addUser(Long mid, Role role, String password) throws DBException  // Add a particular user to the system.
  method public void setSecurityQuestionAnswer(String question, String answer, long mid) throws DBException  // Reset the security question and answer for a particular user
  method public String getUserName(long mid) throws DBException, iTrustException  // Returns the user name of a user from just the MID
  method public Role getUserRole(long mid) throws DBException, iTrustException  // Returns the role of a particular MID
  method public void resetPassword(long mid, String password) throws DBException  // Change the password of a particular user
  method public String getSecurityQuestion(long mid) throws iTrustException  // Return the security question for a particular user.
  method public String getSecurityAnswer(long mid) throws iTrustException  // Return the security answer of a particular user
  method public void recordLoginFailure(String ipAddr) throws DBException  // Record a login failure, which blacklists the ipAddress.
  method public void recordResetPasswordFailure(String ipAddr) throws DBException  // Record a reset password failure, which blacklists the ipAddress.
  method public int getResetPasswordFailures(String ipAddr) throws DBException  // Return the number of failures from resetting a password, given an IP address.
  method public int getLoginFailures(String ipAddr) throws DBException  // Return the number of failures from login failures a password, given an IP address.
  method private void insertLoginFailureRow(String ipAddr, int failureCount, Connection conn) throws DBException, SQLException
  method private void insertResetPasswordRow(String ipAddr, int failureCount, Connection conn) throws DBException, SQLException
  method private void updateFailuresToZero(String ipAddr, Connection conn) throws DBException, SQLException
  method public void resetLoginFailuresToZero(String ipAddr) throws DBException, SQLException
  method private void updateResetFailuresToZero(String ipAddr, Connection conn) throws DBException, SQLException
  method public boolean checkUserExists(long mid) throws DBException  // Check that a user actually exists.
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) is related to presenting the security question and obtaining the answer when the security question/answer has been set. The source code (2) is related to database access and authentication.

Upon closer inspection, I can see that the source code (2) has a method called `setSecurityQuestionAnswer` which is responsible for resetting the security question and answer for a particular user. This method is likely to be related to the requirement (1) as it deals with the same functionality.

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The method setSecurityQuestionAnswer(String, String, long) is called when the security question/answer has been set.
   - Cited name: `setSecurityQuestionAnswer`
   - Verdict: **supported**. Checker's reason: The method name and its description indicate that it is used to set the security question and answer, not to retrieve or check them.

2. Claim: The method setSecurityQuestionAnswer(String, String, long) presents the security question to the user.
   - Cited name: `setSecurityQuestionAnswer`
   - Verdict: **unsupported**. Checker's reason: The method name and parameters do not suggest presenting the question to the user, but rather updating the user's security question and answer in the database.

3. Claim: The method setSecurityQuestionAnswer(String, String, long) obtains the answer from the user.
   - Cited name: `setSecurityQuestionAnswer`
   - Verdict: **unsupported**. Checker's reason: The method parameters are named 'question' and 'answer', which are set as the security question and answer respectively, but there is no code that suggests the user is prompted to input the answer.

4. Claim: The method setSecurityQuestionAnswer(String, String, long) updates the security question and answer in the database.
   - Cited name: `setSecurityQuestionAnswer`
   - Verdict: **supported**. Checker's reason: The code shows that the method updates the database with the new security question and answer.

5. Claim: The method setSecurityQuestionAnswer(String, String, long) is called when the security question/answer has been set, which is a condition specified in the requirement.
   - Cited name: `setSecurityQuestionAnswer`
   - Verdict: **supported**. Checker's reason: The method name and parameters match the typical pattern for setting a security question/answer, and the comment above the method also mentions resetting the security question and answer.

---

## LL-K02: false link kept

- Project: eTour_en. Requirement `UC13`, code file `TouristTableModel` (retrieval rank 3 of 20; 9,137 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (5): `BeanTourist`, `DBTourist`, `IDBTourist`, `ITouristAgencyManager`, `Tourist`
- Other requirements this code file is linked to in the gold standard (1): `UC12`
- Verification: 5 claims, share of supported claims 0.40 (kept if at least 0.2)

**Requirement text**

```text
Use case name: Active / InactiveTouristAccount 
Description: Enable or disable the account of a tourist. 
Participating Actor: initialization Agency Operator 
Entry Operator conditions: The Agency is in the form of a tourist. 
Flow of events User System: 
1. Activate the feature for the activation / deactivation by a given sheet tourist. 
2 Asks for confirmation of activation / deactivation. 
3 Confirm the operation. 
4 Enable / disable the account of the visitor you selected. 
Exit conditions: The notification of the outcome. 
Interruption of the connection to the server ETOUR. 
Quality requirements:
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class TouristTableModel extends AbstractTableModel  // <b> TouristTableModel </ b> <p> Acts as a container of data from the tourists who have Be displayed in a JTable.
  field private static final String[] headers = { "Status", "Name", "Name", "E-Mail", "Phone", "Date of Birth", "City of Birth", "Address", "City", "CPC", "test", "Save" }
  field private static final Class[] columnClasses = { Boolean.class, String.class, String.class, String.class, String.class, Date.class, String.class, String.class, String.class, String.class, String.class, 
  field private Vector<Object[]> data
  constructor public TouristTableModel()  // Default Constructor.
  constructor public TouristTableModel(ArrayList<BeanTourist> pTourist)  // Create a model of the table and loads the data provided through an array of BeanCulturalHeritage.
  method public int getColumnCount()  // Returns the number of columns provided by the model.
  method public int getRowCount()  // Returns the number of rows currently in the model.
  method public String getColumnName(int pColumn) throws IllegalArgumentException  // Returns the column name from the index provided.
  method public Object getValueAt(int pRow, int pColumn) throws IllegalArgumentException  // Returns the object in the model to the row and column provided.
  method public Class getColumnClass(int pColumn) throws IllegalArgumentException  // Returns the class of objects in the column of which is provided in the index.
  method public boolean isCellEditable(int pRow, int pColumn) throws IllegalArgumentException  // Returns whether the selected cell editable.
  method public void setValueAt(Object value, int row, int col)  // The method is inherited by the TableModel not setValueAt Necessary because not provided for the possibility of amending a Single cell.
  method public int activeTourist(int pRow) throws IllegalArgumentException  // Enables or disables the tourist in the selected row.
  method public boolean isActiveto(int pRow) throws IllegalArgumentException  // Determines if a visitor to the selected row is enabled or disabled.
  method public void insertTourist(BeanTourist pTourist) throws IllegalArgumentException  // Enter data for a tourist in the model since its Bean.
  method public void updateTourist(BeanTourist pTourist) throws IllegalArgumentException  // Update the information of the tourist in the model (if any) With the bean supplied input.
  method public int getID(int pRow) throws IllegalArgumentException  /
[... cut here; 257 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can conclude that there is a traceability link between them.

The requirement (1) describes a use case for enabling or disabling a tourist's account, which involves a series of steps and interactions between the user and the system. The source code (2) is a Java class called `TouristTableModel` that appears to be responsible for displaying data related to tourists in a table.

Upon closer inspection, I notice that the `TouristTableModel` class has a method called `activeTourist(int pRow)` that enables or disables a tourist's account based on the row index provided. This method is likely responsible for implementing the functionality described in the requirement (1).

Additionally, the `TouristTableModel` class has a method called `isActiveto(int pRow)` that determines whether a tourist's account is enabled or disabled. This method is also related to the functionality described in the requirement (1).

Therefore, based on the analysis, I conclude that there is a traceability link between the requirement (1) and the source code (2).

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code contains a method called `activeTourist` that enables or disables a tourist's account.
   - Cited name: `activeTourist`
   - Verdict: **supported**. Checker's reason: The method name and its description match the claim.

2. Claim: The `activeTourist` method takes an integer `pRow` as input, which represents the row number of the tourist to be enabled or disabled.
   - Cited name: `pRow`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The `activeTourist` method updates the value of the first column of the row specified by `pRow` to indicate whether the tourist's account is enabled or disabled.
   - Cited name: `data.get(pRow)[0]`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The `activeTourist` method returns the ID of the tourist whose account was enabled or disabled.
   - Cited name: `getID(pRow)`
   - Verdict: **unsupported**. Checker's reason: The code provided is for the `getID` method, not the `activeTourist` method.

5. Claim: The `activeTourist` method is called in the context of enabling or disabling a tourist's account, which is a key aspect of the `Active / InactiveTouristAccount` use case.
   - Cited name: `activeTourist`
   - Verdict: **supported**. Checker's reason: The method name and its description suggest that it is indeed related to enabling or disabling a tourist's account.

---

## LL-K03: false link kept

- Project: eTour_en. Requirement `UC2`, code file `TouristAgencyManager` (retrieval rank 6 of 20; 10,298 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (6): `BeanCulturalHeritage`, `CulturalHeritage`, `CulturalHeritageAgencyManager`, `CulturalHeritageChecker`, `DBCulturalHeritage`, `ICulturalHeritageAgencyManager`
- Other requirements this code file is linked to in the gold standard (4): `UC14`, `UC15`, `UC16`, `UC24`
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
Use case name: InsertCulturalHeritage 
Description: Inserts a new cultural object in the system. 
Participating Actor: initialization Agency Operator 
Entry Operator conditions: The agency has logged. 
Flow of events User System: 
1. Activate the feature for the insertion of a new cultural good. 
2 Displays the corresponding form. 
3 Fill out the form with the data of the cultural and submit. 
4 Verify the data entered and asks for confirmation of the transaction. Where the data is invalid or insufficient, the system activates the use case Errored. 
5 Confirm the operation. 
6. Memorize your new cultural good. 
Exit conditions: The system shall notify the proper inclusion of the cultural. 
Operator Agency cancels the operation. 
Interruption of the connection to the server ETOUR. 
Quality requirements:
The system requirements will not accept duplicates cultural heritage.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class TouristAgencyManager extends TouristCommonManager implements ITouristAgencyManager  // Class that implements the interface for managing the side Tourists Agency and extends UnicastRemoteObject for communication in remote Provides basic methods for handling and additional methods for ret
  field private IDBVisitBC feedbackBC
  field private IDBVisitPR feedbackPR
  constructor public TouristAgencyManager() throws RemoteException
  method public ArrayList<BeanTourist> getTourist() throws RemoteException
  method public ArrayList<BeanTourist> getTourist(boolean statusAccount) throws RemoteException
  method public boolean activeTourist(int pIdTourist) throws RemoteException
  method public boolean disactiveTourist(int pIdTourist) throws RemoteException
  method public boolean delete(int pIdTourist) throws RemoteException
  method public ArrayList<BeanVisitBC> getFeedbackBC(int pIdTourist) throws RemoteException
  method public ArrayList<BeanVisitPR> getFeedbackPR(int pIdTourist) throws RemoteException
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement (1) and the source code (2) to see if the functionality described in the requirement is implemented in the source code.

The requirement (1) describes a use case called "InsertCulturalHeritage" which involves inserting a new cultural object in the system. The requirement specifies the participating actors, entry conditions, flow of events, and exit conditions.

The source code (2) is a Java class called "TouristAgencyManager" which appears to be responsible for managing tourists and their feedback. The class has several methods for retrieving and modifying tourist data, as well as retrieving feedback.

After analyzing the source code, I did not find any direct implementation of the "InsertCulturalHeritage" use case. The methods in the "TouristAgencyManager" class do not seem to be related to inserting cultural objects.

However, I did find that the "TouristAgencyManager" class has methods for retrieving feedback, which is related to the "InsertCulturalHeritage" use case. The "getFeedbackBC" and "getFeedbackPR" methods retrieve feedback issued by tourists for cultural objects.

Based on this analysis, I would say that there is a traceability link between the requirement (1) and the source code (2) because the source code implements some of the functionality related to the "InsertCulturalHeritage" use case, specifically the retrieval of feedback.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The class TouristAgencyManager has a method getFeedbackBC that retrieves feedback issued by tourists for cultural heritage.
   - Cited name: `getFeedbackBC`
   - Verdict: **supported**. Checker's reason: supported

2. Claim: The method getFeedbackBC takes an integer parameter pIdTourist, which is used to identify the tourist for whom the feedback is retrieved.
   - Cited name: `pIdTourist`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The method getFeedbackBC returns an ArrayList containing the feedback issued by tourists for cultural heritage.
   - Cited name: `toReturn`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The class TouristAgencyManager has a method getFeedbackPR that retrieves feedback issued by tourists for cultural heritage.
   - Cited name: `getFeedbackPR`
   - Verdict: **unsupported**. Checker's reason: The method getFeedbackPR is defined in the code and its name suggests it retrieves feedback, but the exact type of feedback is not specified.

5. Claim: The method getFeedbackPR takes an integer parameter pIdTourist, which is used to identify the tourist for whom the feedback is retrieved.
   - Cited name: `pIdTourist`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K04: false link kept

- Project: SMOS. Requirement `SMOS50`, code file `ServletShowUserClassroomForm` (retrieval rank 16 of 20; 254 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (19): `Role`, `ServletAddTeachingAsTeacher`, `ServletAssignParentStudent`, `ServletAssignRole`, `ServletAssignStudentClassroom`, `ServletDeleteUser`, `ServletInsertUser`, `ServletRemoveStudentClassroom`, `ServletRemoveTeachingAsTeacher`, `ServletReportTeachings`, `ServletShowTeacherTeachingFormByClass`, `ServletShowUserDetails`, `ServletShowUserList`, `ServletShowUserRoleForm`, `ServletShowUserTeachingForm`, `ServletUpdateUser`, `User`, `UserListItem`, `managerUser`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.40 (kept if at least 0.2)

**Requirement text**

```text
Nome: AccettaIscrizioneStudente
Attori: Amministratore
Descrizione: Consente all'amministratore di accettare l'iscrizione al sistema di uno studente
Precondizioni:
•	L'utente ha già svolto il caso d'uso “Visualizza Richieste di Iscrizione” •	L'utente clicca sul pulsante “Accetta” associato ad una richiesta di iscrizione
Sequenza degli eventi
Utente
Sistema
1 . Attiva il nuovo utente nel sistema.
2. Visualizza l'elenco delle iscrizioni ancora da attivare
Postcondizioni:
• • •
L’utente ha accettato una richiesta di iscrizione al sistema L'utente interrompe l'operazione Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletShowUserClassroomForm extends HttpServlet
  field private static final long serialVersionUID = -8625643776134227947L
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import javax.servlet.http.HttpServlet;

public class ServletShowUserClassroomForm extends HttpServlet {

	/**
	 * 
	 */
	private static final long serialVersionUID = -8625643776134227947L;

	/**
	 * 
	 */
	
	

}
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, let's analyze the requirement (1) and the source code (2).

The requirement (1) describes a use case where an administrator accepts a student's registration to the system. The steps involved are:

1. Activating the new user in the system.
2. Displaying the list of pending registrations.
3. Accepting a registration request.

The source code (2) is a Java class that extends HttpServlet, which is a class in the Java Servlet API. The class has a serialVersionUID field, but it does not seem to be related to the functionality described in the requirement.

However, the structural summary of the source code (2) mentions that the class extends HttpServlet. This is a crucial detail. The requirement (1) mentions that the administrator clicks on a "Accetta" (Accept) button associated with a registration request. This button is likely a UI element that triggers a servlet to handle the acceptance of the registration request.

Given this information, it appears that the source code (2) is related to the functionality described in the requirement (1). The servlet class is likely responsible for handling the acceptance of registration requests, which matches the steps described in the requirement.

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code defines a class that extends HttpServlet, which is a class used for handling HTTP requests.
   - Cited name: `ServletShowUserClassroomForm`
   - Verdict: **supported**. Checker's reason: supported

2. Claim: The class ServletShowUserClassroomForm has a method that handles HTTP requests, but it does not implement the functionality described in the requirement.
   - Cited name: `ServletShowUserClassroomForm`
   - Verdict: **supported**. Checker's reason: The code shows that the class ServletShowUserClassroomForm extends HttpServlet, which is a class that handles HTTP requests.

3. Claim: The requirement describes a functionality that involves accepting student registrations, but the source code does not contain any method or field related to this functionality.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code does not contain any method or field that matches the description of the 'AccettaIscrizioneStudente' requirement.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code does not contain any method or field that matches the description of the 'Attiva il nuovo utente nel sistema' postcondition.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R01: false link removed

- Project: SMOS. Requirement `SMOS24`, code file `ServletShowTeacherTeachingFormByClass` (retrieval rank 17 of 20; 4,025 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (20): `Address`, `Classroom`, `ManagerAddress`, `ManagerClassroom`, `ManagerTeaching`, `ServletAddRemoveTeachingsAsAddress`, `ServletAddressTeachings`, `ServletDeleteAddress`, `ServletDeleteClassroom`, `ServletDeleteTeaching`, `ServletInsertAddress`, `ServletInsertClassroom`, `ServletInsertTeaching`, `ServletShowAddressDetails`, `ServletShowAddressList`, `ServletShowClassroomDetails`, `ServletShowClassroomList`, `ServletShowTeachingDetails`, `ServletUpdateTeaching`, `Teaching`
- Other requirements this code file is linked to in the gold standard (13): `SMOS10`, `SMOS11`, `SMOS12`, `SMOS13`, `SMOS49`, `SMOS5`, `SMOS50`, `SMOS51`, `SMOS6`, `SMOS67`, `SMOS7`, `SMOS8`, `SMOS9`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome:VisualizzaDettagliInsegnamento
Attori: Amministratore
Descrizione: Permette di visualizzare i dettagli di un insegnamento
Precondizioni:
•	L’utente ha già effettuato il login • L’utente ha già eseguito il caso d’uso “VisualizzaElencoInsegnamenti” e il
sistema sta visualizzando l’elenco degli insegnamenti •	L’utente clicca sul pulsante “dettagli insegnamento”
Sequenza degli eventi
Utente
Sistema
1.	Visualizza la schermata con i dettagli di un singolo insegnamento.
Postcondizioni:
•	L’utente visualizza le informazioni dettagliate di un singolo insegnamento •	Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletShowTeacherTeachingFormByClass extends HttpServlet  // Servlet utilizzata per visualizzare tutti gli anni accademici presenti nel db.
  field private static final long serialVersionUID = -3988115259356084996L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import smos.Environment;
import smos.bean.Classroom;
import smos.bean.Teaching;
import smos.bean.User;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerClassroom;
import smos.storage.ManagerTeaching;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;
import java.io.IOException;
import java.sql.SQLException;
import java.util.Collection;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

/**
 * Servlet utilizzata per visualizzare tutti gli anni accademici presenti nel
 * db.
 * 
 * @author Giulio D'Amora
 * @version 1.0
 * 
 *          2009 – Copyright by SMOS
 */
public class ServletShowTeacherTeachingFormByClass extends HttpServlet {

	private static final long serialVersionUID = -3988115259356084996L;

	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		String gotoPage = "./persistentDataManagement/userManagement/teacherTeachings.jsp";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		Collection<Teaching> teachingList = null;
		ManagerUser managerUser = ManagerUser.getInstance();
		User loggedUser = (User) session.getAttribute("loggedUser");
		//User teacher = (User) session.getAttribute("user");
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			}
			if (!managerUser.isAdministrator(loggedUser)) {
				errorMessage = "L'Utente collegato non ha accesso alla "
						+ "funzionalita'!";
				gotoPage = "./error.jsp";
			}
			// recuperiamo l'id della classe selezionata
			int selectedClassId = Integer.valueOf(pRequest.getParameter("classId"));
			ManagerTeaching managerTeaching = ManagerTeaching.getInstance();
			//Calcoliamo l'elenco degli insegnamenti associati alla class eselezionata
			teachingList = managerTeaching.getTeachingsByClassroomId(selectedClassId);
			session.setAttribute("teachingList", teachingList);
			Classroom selectedClass = ManagerClassroom.getInstance().getClassroomByID(selectedClassId);
			session.setAttribute("selectedClass", selectedClass);
			pResponse.sendRedirect(gotoPage);
			return;

		} catch (SQLException sqlException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ sqlException.getMessage();
			gotoPage = "./error.jsp";
			sqlException.printStackTrace();
		} catch (EntityNotFoundException entityNotFoundException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ connectionException.getMessag
[... cut here; 1024 more characters]
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement is for a feature called "VisualizzaDettagliInsegnamento" (View Teaching Details), which allows an administrator to view the details of a teaching. The requirement describes the preconditions, sequence of events, and postconditions for this feature.

The source code is for a servlet called "ServletShowTeacherTeachingFormByClass", which appears to be responsible for displaying a form for viewing teacher teachings.

Upon analyzing the source code, we can see that it is related to user management and teaching details, but it does not seem to be directly related to the specific feature described in the requirement. The servlet is used to display a form for viewing teacher teachings, but it does not seem to be implementing the specific functionality described in the requirement.

However, upon closer inspection, we can see that the servlet is used to display a form for viewing teacher teachings, which is related to the requirement for viewing teaching details. The servlet uses the ManagerTeaching class to retrieve the list of teachings associated with a selected class, which is similar to the sequence of events described in the requirement.

Therefore, based on the analysis, I would say that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The servlet is used to display the details of a single teaching.
   - Cited name: `gotoPage`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The servlet uses the ManagerTeaching instance to retrieve the list of teachings associated with a selected class.
   - Cited name: `managerTeaching`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The servlet uses the ManagerClassroom instance to retrieve the selected class.
   - Cited name: `ManagerClassroom`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The servlet checks if the logged user is an administrator before proceeding.
   - Cited name: `managerUser`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The servlet displays the details of a single teaching by redirecting the user to a specific JSP page.
   - Cited name: `gotoPage`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R02: false link removed

- Project: iTrust. Requirement `UC30S1`, code file `ViewMyMessagesAction` (retrieval rank 8 of 20; 8,036 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (3): `EmailUtil`, `MessageDAO`, `SendMessageAction`
- Other requirements this code file is linked to in the gold standard (3): `UC30S3`, `UC30S4`, `UC30S5`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
A patient or personal representative for a patient chooses to send a message to an LHCP (no multiple recipients allowed in a single message). The patient/representative is presented with a pull down menu of his/her DLHCP. The patient/representative chooses one of these DLHCP and types the subject (up to 100 characters) and text of a message (up to 1000 characters), and clicks the send button. A row for showing the message subject, the name of the recipient, and the timestamp (which includes both date and time) is then visible in the patient/representative¡¯s message outbox. A bolded row for showing the message subject, the name of sender, and the timestamp is then visible in the LHCP's message inbox. A fake email is sent to the LHCP alerting the user that a new message has arrived. After a message is sent, the patient or personal representative is directed to his/her message outbox.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ViewMyMessagesAction  // Action class for ViewMyMessages.jsp
  field private long loggedInMID
  field private PatientDAO patientDAO
  field private PersonnelDAO personnelDAO
  field private MessageDAO messageDAO
  constructor public ViewMyMessagesAction(DAOFactory factory, long loggedInMID)  // Set up defaults
  method public List<MessageBean> getAllMyMessages() throws SQLException  // Gets all the messages for the logged in user
  method public List<MessageBean> getAllMyMessagesTimeAscending() throws SQLException  // Gets all the messages for the logged in user and sorts by ascending time
  method public List<MessageBean> getAllMyMessagesNameAscending() throws SQLException  // Gets all the messages for the logged in user and sorts names in ascending order
  method public List<MessageBean> getAllMyMessagesNameDescending() throws SQLException  // Gets all the messages for the logged in user and sorts name in descending order
  method public List<MessageBean> getAllMySentMessages() throws SQLException  // Gets all the sent messages for the logged in user
  method public List<MessageBean> getAllMySentMessagesTimeAscending() throws SQLException  // Gets all the messages for the logged in user and sorts by ascending time
  method public List<MessageBean> getAllMySentMessagesNameAscending() throws SQLException  // Gets all the messages for the logged in user and sorts names in ascending order
  method public List<MessageBean> getAllMySentMessagesNameDescending() throws SQLException  // Gets all the messages for the logged in user and sorts name in descending order
  method public String validateAndCreateFilter(String filter)
  method public List<MessageBean> filterMessages(List<MessageBean> messages, String filter) throws iTrustException, ParseException  // Gets a list of messages for a user based on their filter criteria.
  method public String getName(long mid) throws iTrustException  // Gets a patient's name from their MID
  method public String getPersonnelName(long mid) throws iTrustException  // Gets a personnel's name from their MID
  method public void setRead(MessageBean mBean)  // Set the state of the MessageBean to read, after it is read by a user.
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes a feature of the system that allows a patient or personal representative to send a message to an LHCP. The requirement mentions the user interface, where the patient/representative is presented with a pull down menu of their DLHCP, and the functionality of sending a message, including the subject and text of the message.

The source code (2) is related to the "ViewMyMessages" action, which is responsible for displaying the messages of a user. The code includes methods for getting all messages, getting messages sorted by time or name, and filtering messages based on certain criteria.

Based on the analysis, I can see that the source code (2) is related to the requirement (1) in the sense that it provides the functionality for sending and displaying messages, which is mentioned in the requirement. However, the source code does not directly implement the specific functionality of sending a message to an LHCP, but rather provides a more general functionality for displaying messages.

Therefore, I would say that there is a traceability link between the two artifacts, but it is not a direct link. The source code (2) is related to the requirement (1) in a more indirect way, as it provides the underlying functionality for displaying messages, which is a part of the larger feature described in the requirement.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code allows a patient or personal representative to choose a DLHCP from a pull-down menu.
   - Cited name: `patientDAO`
   - Verdict: **unsupported**. Checker's reason: The code snippet only shows a private field declaration for a DAO (Data Access Object) and does not contain any UI elements or logic related to a pull-down menu.

2. Claim: The source code allows a patient or personal representative to type a message subject and text.
   - Cited name: `validateAndCreateFilter`
   - Verdict: **unsupported**. Checker's reason: unsupported

3. Claim: The source code sends a fake email to the LHCP alerting the user that a new message has arrived.
   - Cited name: `setRead`
   - Verdict: **unsupported**. Checker's reason: The code does not mention sending an email, let alone a fake one.

4. Claim: The source code displays a row for showing the message subject, the name of the recipient, and the timestamp in the patient/representative's message outbox.
   - Cited name: `filterMessages`
   - Verdict: **unsupported**. Checker's reason: The code does not display a row for showing the message subject, the name of the recipient, and the timestamp in the patient/representative's message outbox. It appears to be a method for filtering messages, not displaying them.

5. Claim: The source code displays a bolded row for showing the message subject, the name of sender, and the timestamp in the LHCP's message inbox.
   - Cited name: `filterMessages`
   - Verdict: **unsupported**. Checker's reason: The code does not display anything, it is a Java method for filtering messages based on certain criteria.

---

## LL-R03: false link removed

- Project: iTrust. Requirement `UC40S2`, code file `TransactionType` (retrieval rank 8 of 20; 3,523 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (0): none
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
A user (a patient) chooses to display his/her appointments in the current month together with his/her office visit dates, prescription dates, and lab procedure dates of the current month on a calendar for the current month. His/her appointments shall be displayed on the calendar [S3]. The user can select an appointment from the calendar to read the appointment's details [S4]. In the calendar, the date entry with an office visit shall display a label as the diagnoses (i.e., ICD-9CM codes) for the office visit. The user can select an office visit from the calendar to read the visit's details [S5]. In the calendar, the date entry with a prescription date (i.e., the date of the office visit the medication was prescribed on) shall display a label for the medications prescribed (i.e., NDC, see Data Format 6.6) in the prescription. The user can select a prescription from the calendar to read the prescription's details [S6]. In the calendar, the date entry with a laboratory procedure (i.e., the entry of the its last status update date) shall display a label as the LOINC code for the laboratory procedure. The user can select a laboratory procedure from the calendar to read the laboratory procedure's details [S7].
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public enum TransactionType  // All of the possible transaction types, in no particular order, used in producing the operational profile.
  field public static final String patientViewableStr = "1,3,5,7,8,14,16,19,21,22,30,39,45"
  field public static final int[] patientViewable = { 1, 3, 5, 7, 8, 14, 16, 19, 21, 22, 30, 39, 45 }
  constructor private TransactionType(int code, String description)
  field private int code
  field private String description
  method public int getCode()
  method public String getDescription()
  method public static TransactionType parse(int code)
```

**The code itself** (shown because the outline says little)

```java
package edu.ncsu.csc.itrust.enums;

/**
 * All of the possible transaction types, in no particular order, used in producing the operational profile.
 */
public enum TransactionType {
	ENTER_EDIT_DEMOGRAPHICS(1, "Enter/Edit patient/personnel demographics"),
	DECLARE_HCP(2, "View HCP / Change designation"),
	ALLOW_DISALLOW_ACCESS(3, "Allow/Disallow access to patient diagnosis"),
	VIEW_ACCESS_LOG(4, "View patient's record access log"),
	VIEW_RECORDS(5, "View patient's medical records"),
	AUTHENTICATE_USER(6, "Authenticate user"),
	ENTER_EDIT_PHR(7, "Enter/Edit Personal Health Information"),
	DOCUMENT_OFFICE_VISIT(8, "Document an office visit"),
	CREATE_DISABLE_PATIENT_HCP(9, "Create or disable a patient or hcp"),
	MANAGE_DIAGNOSIS_CODE(10, "Manage ICD9CM diagnosis codes"),
	REQUEST_BIOSURVEILLANCE(11, "Request biosurveillance"),
	MANAGE_PROCEDURE_CODE(12, "Manage CPT Procedure Codes"),
	MANAGE_DRUG_CODE(13, "Manage ND Drug Codes"),
	IDENTIFY_RISK_FACTORS(14, "Identify risk factors for chronic diseases"),
	CAUSE_OF_DEATH(15, "Examine cause-of-death trends"),
	DECLARE_REPRESENTATIVE(16, "Declare Personal Health Representative"),
	PATIENT_REMINDERS(17, "Proactively determine necessary patient care"),
	MAINTAIN_HOSPITALS(18, "Maintain hospital listing"),
	VIEW_PRESCRIPTION_REPORT(19, "View prescription report"),
	VIEW_HOSPITAL_STATS(20, "View hospital statistics"),
	VIEW_COMPREHENSIVE_RECORD(21, "View comprehensive patient report"),
	VIEW_EMERGENCY_REPORT(22, "View emergency patient report"),
	COMPREHENSIVE_REPORT_REQUEST(28, "Comprehensive patient report"),
	VIEW_LAB_PROCEDURE(29, "View lab procedure"),
	ENTER_EDIT_LAB_PROCEDURE(30, "Enter/Edit lab procedure"),
	MANAGE_LOINC(31, "Enter/Edit LOINC Code"),
	ADD_PATIENT_SURVEY(32, "Added Patient Survey"),
	View_HCP_SURVEY_RESULTS(33, "View HCP survey results"),
	VIEW_PATIENT_LIST(34, "View Patient List"),
	FIND_HCPS_WITH_EXP(35, "Find LHCPs with experience with a diagnosis"),
	VIEW_HEALTH_RECORDS(36, "View Patient Health Records"),
	VIEW_OFFICE_VISIT(37, "View Office Visit"),
	ADD_PRESCRIPTION(38, "Add Prescription"),
	UPDATE_OFFICE_VISIT(39, "Update an Office Visit"),
	SEND_MESSAGE(40, "Send a Message"),
	VIEW_RENEWAL_NEEDS_PATIENTS(41, "View renewal needs patients"),
	SEND_REFERRAL(42, "Refer patient to hcp"),
	CREATE_DISABLE_ER(43, "Create/disable emergency responder"),
	TELEMEDICINE_MONITORING(45, "Telemedicine monitoring"),
	CREATE_DISABLE_PHA(47, "Create/disable public health agent"),
	DRUG_INTERACTION(48, "Drug Interaction"),
	ADVERSE_EVENT(49, "Adverse Event Report"),
	LOGIN_FAILURE(50, "Login Failure"),
	UPDATE_APPT_TYPE(51, "Update an Appointment Type"),
	ADD_APPT_TYPE(52, "Add an Appointment Type"),
	ADD_APPT(53, "Appointment Added"),
	SEND_REMINDERS(54, "Reminders Sent");


	
	// S1, S3, S5, S7, S8, S14, S16, S19, S21, S22.
	public static final String patientViewableStr = "1,3,5,7,8,14,16,19,21,22,30,39,45";
	public static final int[] patientViewable = { 1, 3, 5, 7, 8, 14, 16, 19, 21, 22, 30, 
[... cut here; 522 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that there is no direct implementation of the requirement in the source code. The source code is related to transaction types, which is not directly related to the requirement of displaying appointments, office visit dates, prescription dates, and lab procedure dates on a calendar.

However, there is a field `patientViewableStr` in the source code that contains a list of transaction types that are related to patient viewable data. The list includes `3, 5, 7, 8, 14, 16, 19, 21, 22`, which are related to displaying appointments, office visit dates, prescription dates, and lab procedure dates on a calendar.

Therefore, I would say that there is a traceability link between the two artifacts, but it is indirect. The source code is related to the requirement through the `patientViewableStr` field, which suggests that the requirement is implemented using some of the transaction types defined in the source code.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code defines an enum called TransactionType with a value called VIEW_OFFICE_VISIT (37) that corresponds to the requirement to display office visit dates on the calendar.
   - Cited name: `VIEW_OFFICE_VISIT`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code defines an enum called TransactionType with a value called VIEW_LAB_PROCEDURE (29) that corresponds to the requirement to display laboratory procedure dates on the calendar.
   - Cited name: `VIEW_LAB_PROCEDURE`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code defines an enum called TransactionType with a value called MANAGE_LOINC (31) that corresponds to the requirement to display LOINC codes for laboratory procedures on the calendar.
   - Cited name: `MANAGE_LOINC`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code defines an enum called TransactionType with a value called VIEW_PRESCRIPTION_REPORT (19) that corresponds to the requirement to display prescription dates on the calendar.
   - Cited name: `VIEW_PRESCRIPTION_REPORT`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code defines an enum called TransactionType with a value called VIEW_COMPREHENSIVE_RECORD (21) that corresponds to the requirement to display appointments on the calendar.
   - Cited name: `VIEW_COMPREHENSIVE_RECORD`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L01: correct link lost

- Project: SMOS. Requirement `SMOS30`, code file `ServletInsertJustify` (retrieval rank 16 of 20; 4,319 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (17): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `Note`, `RegisterLine`, `ServletComputateStatistics`, `ServletDeleteJustify`, `ServletDeleteNote`, `ServletInsertJustify`, `ServletInsertNewNote`, `ServletShowJustifyDetails`, `ServletShowJustifyList`, `ServletShowNoteDetails`, `ServletShowRegister`, `ServletUpdateJustify`, `ServletUpdateRegister`
- Other requirements this code file is linked to in the gold standard (20): `SMOS27`, `SMOS28`, `SMOS29`, `SMOS31`, `SMOS32`, `SMOS33`, `SMOS34`, `SMOS35`, `SMOS36`, `SMOS37`, `SMOS38`, `SMOS39`, `SMOS40`, `SMOS41`, `SMOS42` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: InserisciRitardiAdmin
Attori: Amministratore
Descrizione: Digitalizzazione del Registro, inserimento dati da parte dell’Amministratore
Precondizioni:
• • •
L'utente deve essere loggato al sistema come Amministratore L'utente ha svolto il caso d’uso “VisualizzaDettagliSingoloRegistro” Seleziona la data in cui vuole inserire le informazioni.
Sequenza degli eventi
Utente
Sistema
2. Compila il form inserendo studenti con ritardo e clicca “Salva”
1. Aggiorna la schermata visualizzata in base alla data
3.	Invia	i	dati	al	server.
4. Visualizza i dati del registro aggiornati.
Postcondizioni:
• I dati dei ritardi sono stati inseriti nel sistema, ed il sistema ha inviato le notifiche ai genitori. Il sistema rimane sulla schermata del registro.
•	L’amministratore interrompe l’operazione. •	Connessione al server SMOS interrotta.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletInsertJustify extends HttpServlet
  field private static final long serialVersionUID = 1252760418542867296L
  method public void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.registerManagement;

import java.io.IOException;
import java.sql.SQLException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

import smos.Environment;
import smos.bean.Absence;
import smos.bean.Justify;
import smos.bean.User;
import smos.exception.DuplicatedEntityException;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerRegister;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;
import smos.utility.Utility;

public class ServletInsertJustify extends HttpServlet {

	/**
	 * 
	 */
	private static final long serialVersionUID = 1252760418542867296L;
	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	public void doGet(HttpServletRequest pRequest, 
			HttpServletResponse pResponse) {
		String gotoPage = "./registerManagement/showClassroomList.jsp";
		String errorMessage = "";
		
		HttpSession session = pRequest.getSession();
		ManagerUser managerUser = ManagerUser.getInstance();
		User loggedUser = (User) session.getAttribute("loggedUser");
		
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			}
			if (!managerUser.isAdministrator(loggedUser)) {
				errorMessage =  "L'Utente collegato non ha accesso alla " +
						"funzionalita'!";
				gotoPage = "./error.jsp";
			}
		ManagerRegister mR= ManagerRegister.getInstance();
			Justify justify=new Justify();
			justify.setAcademicYear(Integer.parseInt(pRequest.getParameter("academicYear")));
			
			justify.setDateJustify(Utility.String2Date(pRequest.getParameter("date")));
			
			justify.setIdUser(Integer.parseInt(pRequest.getParameter("idUser")));
			String idA= pRequest.getParameter("idAbsence");
			int idAbsence=Integer.parseInt(idA);
			
			//String idC = pRequest.getParameter("idClassroom");
			//int idClassroom= Integer.parseInt(idC);
			
			//gotoPage+=idClassroom;
			Absence absence = mR.getAbsenceByIdAbsence(idAbsence);
			
			if(!mR.exists(absence)){
				errorMessage =  "assenza non prensente nel db!";	
					gotoPage = "./error.jsp";
			}
			
			//inserimento giustifica
			
			if(!mR.exists(justify)){
				mR.insertJustify(justify, absence);
				session.setAttribute("justify", justify);
				
			}else 
				throw new DuplicatedEntityException("Giustifica gia' esistente");
			
		} catch (SQLException SQLException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + SQLException.getMessage();
			gotoPage = "./error.jsp";
			SQLException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		} catch (EntityNotFoundException entityNotFoundException) {
			errorMessage
[... cut here; 1318 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement (1) and the source code (2), I can see that the requirement describes a functionality for an administrator to insert delays (ritardi) into the system, which involves updating the registry and sending notifications to parents. The source code (2) is a Java servlet that handles HTTP requests and responses.

Upon closer inspection, I can see that the servlet `ServletInsertJustify` has a method `doGet` that handles the insertion of justifications (giustifiche) for absences (assenze). The method takes parameters from the HTTP request, such as the academic year, date, and user ID, and uses them to update the registry and send notifications.

The requirement (1) mentions the following steps:

1. Aggiorna la schermata visualizzata in base alla data (Update the displayed screen based on the date)
2. Invia i dati al server (Send the data to the server)
3. Visualizza i dati del registro aggiornati (Display the updated registry data)

The source code (2) matches these steps, as it updates the registry and sends notifications to parents. Therefore, I conclude that there is a traceability link between the requirement (1) and the source code (2).

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The servlet checks if the user is logged in as an administrator.
   - Cited name: `ManagerUser.getInstance() && !managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The servlet checks if the user has already inserted a justification for the selected absence.
   - Cited name: `if(!mR.exists(justify))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The servlet inserts a new justification into the database if it does not already exist.
   - Cited name: `mR.insertJustify(justify, absence)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The servlet updates the screen displayed based on the selected date.
   - Cited name: `session.setAttribute("gotoPage", gotoPage)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The servlet sends the data to the server.
   - Cited name: `pResponse.sendRedirect(gotoPage)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L02: correct link lost

- Project: SMOS. Requirement `SMOS55`, code file `ServletUpdateRegister` (retrieval rank 4 of 20; 7,321 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (17): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `Note`, `RegisterLine`, `ServletComputateStatistics`, `ServletDeleteJustify`, `ServletDeleteNote`, `ServletInsertJustify`, `ServletInsertNewNote`, `ServletShowJustifyDetails`, `ServletShowJustifyList`, `ServletShowNoteDetails`, `ServletShowRegister`, `ServletUpdateJustify`, `ServletUpdateRegister`
- Other requirements this code file is linked to in the gold standard (20): `SMOS27`, `SMOS28`, `SMOS29`, `SMOS30`, `SMOS31`, `SMOS32`, `SMOS33`, `SMOS34`, `SMOS35`, `SMOS36`, `SMOS37`, `SMOS38`, `SMOS39`, `SMOS40`, `SMOS41` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: InserisciRitardiAta
Attori: Personale ATA
Descrizione: Digitalizzazione del Registro, raccolta dati dal personale ATA classe per classe
Precondizioni:
• • •
L'utente deve essere loggato al sistema come personale ATA L'utente ha svolto il caso d'uso VisualizzaElencoClassiATA Seleziona una classe di cui inserire i dati nel sistema
Sequenza degli eventi
Utente
Sistema
2.	L'utente	seleziona	i	ritardi 3. L'utente clicca “Conferma”
1. Il sistema mostra all'utente una schermata con tutti gli alunni presenti, con a fianco una checkbox “ritardo”. Se selezionata si attivano dei campi di select a lato per selezionare l'ora del ritardo
4. Il sistema invia i dati al server.
Postcondizioni:
•
• •
I dati dei ritardi sono stati inseriti nel sistema. All'utente è mostrata di nuovo la schermata iniziale. Connessione al server SMOS interrotta. L’utente interrompe le operazioni.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletUpdateRegister extends HttpServlet
  field private static final long serialVersionUID = 5966298318913522686L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)
```

**The code itself** (shown because the outline says little)

```java
package smos.application.registerManagement;

import java.io.IOException;
import java.sql.SQLException;
import java.util.Collection;
import java.util.Date;
import java.util.Iterator;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

import smos.Environment;
import smos.bean.Absence;
import smos.bean.Classroom;
import smos.bean.Delay;
import smos.bean.RegisterLine;
import smos.bean.User;
import smos.bean.UserListItem;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.exception.MandatoryFieldException;
import smos.storage.ManagerRegister;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;
import smos.utility.Utility;

public class ServletUpdateRegister extends HttpServlet {

	private static final long serialVersionUID = 5966298318913522686L;
	
	protected void doGet(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		String gotoPage = "./registerManagement/showClassroomList.jsp";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		
		//Variabile booleana utilizzata per verificare se lo studente ha o meno un'assenza
		boolean flag = false;
		
		//Collection utilizzata per la memorizzazione del registro di una particolare data
		Collection<RegisterLine> register = null;
		//Iteratore necessario a scorrere la collection
		Iterator itRegister = null;
		//Variabile temporanea necessaria a leggere le informazioni dalla collection
		RegisterLine tmpRegisterLine = null;
		//Variabile temporanea necessaria a leggere le informazioni dalla collection
		UserListItem student = null;
		
		//Variabile temporanea necessaria all'inserimento delle nuove assenze
		Absence tmpAbsence = null;
		
		//Variabile temporanea necessaria all'inserimento di nuovi ritardi
		Delay tmpDelay = null;
		
		//Classi manager necessarie all'elaborazione
		ManagerUser managerUser = ManagerUser.getInstance();
		ManagerRegister managerRegister = ManagerRegister.getInstance();
		
		//Variabili necessarie per la memorizzazione dei dati provenienti dalla request
		String[] absences = null; //Memorizza gli alunni assenti
		String[] delays = null; //Memorizza gli alunni ritardatari
		
		//Recupero l'utente loggato dalla sessione
		User loggedUser = (User) session.getAttribute("loggedUser");
		//Verifico che l'utente loggato abbia i permessi necessari
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			}

			if (!managerUser.isAdministrator(loggedUser)) {
				errorMessage = "L'Utente collegato non ha accesso alla "
						+ "funzionalita'!";
				gotoPage = "./error.jsp";
				return;
			}
		
		//Recupero i parametri dalla pRequest
		Date date = Utility.String2Date(pRequest.getParameter("date"));
		absences = pRequest.getParameterValues("absences");
		delays = pRequest.getParameterValues("d
[... cut here; 4320 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the requirement describes a specific use case for inserting delays (ritardi) into the system, which involves selecting a class, selecting students with delays, and confirming the insertion of delays.

The source code, specifically the `ServletUpdateRegister` class, implements the functionality described in the requirement. The `doGet` method handles the HTTP request for updating the register, and it includes the logic for inserting delays into the system.

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The servlet handles HTTP requests for the 'InserisciRitardiAta' functionality.
   - Cited name: `ServletUpdateRegister`
   - Verdict: **unsupported**. Checker's reason: The method names doGet and doPost are standard in HttpServlet and typically handle GET and POST requests respectively, but there is no indication that the servlet handles 'InserisciRitardiAta' functionality.
   - Code the checker was shown:

```java
public class ServletUpdateRegister extends HttpServlet
  field private static final long serialVersionUID = 5966298318913522686L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)
```

2. Claim: The servlet checks if the logged user has the necessary permissions to access the functionality.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The servlet retrieves the classroom object from the session.
   - Cited name: `Classroom classroom = ((Classroom) session.getAttribute("classroom"))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The servlet retrieves the register lines for the selected classroom and date.
   - Cited name: `register = managerRegister.getRegisterByClassIDAndDate(classroom.getIdClassroom(), date)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The servlet updates the delays for the selected students.
   - Cited name: `managerRegister.updateDelay(tmpDelay)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L03: correct link lost

- Project: SMOS. Requirement `SMOS41`, code file `ServletInsertNewNote` (retrieval rank 17 of 20; 4,418 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (17): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `Note`, `RegisterLine`, `ServletComputateStatistics`, `ServletDeleteJustify`, `ServletDeleteNote`, `ServletInsertJustify`, `ServletInsertNewNote`, `ServletShowJustifyDetails`, `ServletShowJustifyList`, `ServletShowNoteDetails`, `ServletShowRegister`, `ServletUpdateJustify`, `ServletUpdateRegister`
- Other requirements this code file is linked to in the gold standard (20): `SMOS27`, `SMOS28`, `SMOS29`, `SMOS30`, `SMOS31`, `SMOS32`, `SMOS33`, `SMOS34`, `SMOS35`, `SMOS36`, `SMOS37`, `SMOS38`, `SMOS39`, `SMOS40`, `SMOS42` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: ModificaNota
Attori: Amministratore
Descrizione: Modifica di una Nota Disciplinare
Precondizioni:
•	L'utente deve essere loggato al sistema come Amministratore •	L'utente ha svolto il caso d’uso “VisualizzaDettagliNota”
Sequenza degli eventi
Utente
Sistema
1. L'utente modifica uno o più campi del	form	visualizzato:	Studente, descrizione,	docente,	data.
2. L'utente clicca su “Salva”
3. Il sistema salva le modifiche
Postcondizioni:
• I dati della nota sono stati modificati. Il sistema ritorna alla schermata del registro.
•	L’amministratore interrompe l’operazione •	Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletInsertNewNote extends HttpServlet
  field private static final long serialVersionUID = -6496360730201101300L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.registerManagement;

import java.io.IOException;
import java.sql.SQLException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;
import smos.Environment;
import smos.bean.Classroom;
import smos.bean.Note;
import smos.bean.User;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.exception.MandatoryFieldException;
import smos.storage.ManagerRegister;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;
import smos.utility.Utility;

public class ServletInsertNewNote extends HttpServlet {

	
	
	
	
	
	/**
	 * 
	 */
	private static final long serialVersionUID = -6496360730201101300L;

	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest, 
			HttpServletResponse pResponse) {
		String gotoPage = "";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		ManagerUser managerUser = ManagerUser.getInstance();
		User loggedUser = (User) session.getAttribute("loggedUser");
		
		//instanziare gli oggetti qua
		
		ManagerRegister managerRegister = ManagerRegister.getInstance(); 
		
		
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			} 
			if (!managerUser.isAdministrator(loggedUser)) {
				errorMessage =  "L'Utente collegato non ha accesso alla " +
						"funzionalita'!";
				gotoPage = "./error.jsp";
			} 
			//settare le cose da passare alla session, usare session.setAttribute(String, attribute) 
			
			
			if(pRequest.getParameter("insert")==null){
				User student =(User) session.getAttribute("student"); 
					//managerUser.getUserById(Integer.valueOf((String)pRequest.getAttribute("student")));
				session.setAttribute("student", student);
				session.setAttribute("idStudent", student.getId());
				gotoPage="./registerManagement/insertNewNote.jsp";
			}else{
				
				
				Note nNote= new Note();
				nNote.setAcademicYear(((Classroom) session.getAttribute("classroom")).getAcademicYear());
				nNote.setDateNote(Utility.String2Date(pRequest.getParameter("dateNote")));
				nNote.setIdUser((Integer) session.getAttribute("idStudent"));
				nNote.setTeacher(pRequest.getParameter("noteTeacher"));
				nNote.setDescription(pRequest.getParameter("noteDescription"));
				
				try{
					managerRegister.insertNote(nNote);
					gotoPage="./showNoteList?student="+session.getAttribute("idStudent");
				}catch(MandatoryFieldException e){
					session.setAttribute("error", e.getMessage());
					gotoPage="./registerManagement/insertNewNote.jsp";
				}				
				
			}
			
			
				pResponse.sendRedirect(gotoPage);
			return; 
			
		} catch (SQLException sqlException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + sqlException.getMessage();
			gotoPage = "./error.jsp";
	
[... cut here; 1417 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement (1) and the source code (2), I can see that the requirement describes a functionality for an administrator to modify a Note Disciplinare. The source code (2) is a Java servlet that handles HTTP requests and responses.

Upon closer inspection, I can see that the servlet `ServletInsertNewNote` has a method `doGet` that handles the HTTP GET request for inserting a new note. The method checks if the user is logged in as an administrator and has the necessary permissions to perform the action. If the user is logged in, the method retrieves the necessary data from the session and database, and then inserts a new note into the database.

The requirement (1) mentions that the administrator can modify one or more fields of the form, including the student, description, docente, and data. The source code (2) shows that the servlet `ServletInsertNewNote` has a method `doGet` that handles the HTTP GET request for inserting a new note, which includes retrieving the necessary data from the session and database.

Based on this analysis, I can conclude that there is a traceability link between the requirement (1) and the source code (2).

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code implements the preconditions of the requirement, specifically that the user must be logged in as an Amministratore.
   - Cited name: `ManagerUser.getInstance() && loggedUser == null`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code implements the preconditions of the requirement, specifically that the user has performed the 'VisualizzaDettagliNota' use case.
   - Cited name: `session.getAttribute("loggedUser")`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code implements the sequence of events of the requirement, specifically that the user can modify one or more fields of the form.
   - Cited name: `nNote.setAcademicYear(((Classroom) session.getAttribute("classroom")).getAcademicYear());`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code implements the sequence of events of the requirement, specifically that the user can save the modified fields.
   - Cited name: `managerRegister.insertNote(nNote);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code implements the postconditions of the requirement, specifically that the data of the note is modified.
   - Cited name: `managerRegister.insertNote(nNote);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---
