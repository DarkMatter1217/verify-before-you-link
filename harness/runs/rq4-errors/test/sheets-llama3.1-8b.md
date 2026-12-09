# Evidence sheets: llama3.1-8b, prompt `definition+summary`, test slice

One section per error. Code each one with the codebook (codebook.md).

## LL-K01: false link kept

- Project: eTour_en. Requirement `UC5`, code file `ICulturalHeritageAgencyManager` (retrieval rank 3 of 20; 2,787 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (4): `BeanCulturalHeritage`, `CulturalHeritage`, `CulturalHeritageCommonManager`, `ICulturalHeritageCommonManager`
- Other requirements this code file is linked to in the gold standard (4): `UC2`, `UC24`, `UC3`, `UC4`
- Verification: 5 claims, share of supported claims 0.60 (kept if at least 0.2)

**Requirement text**

```text
Use case name: ViewCulturalHeritageCard 
Description: View the details of the selected cultural. 
Participating Actor: initialization Agency Operator 
Entry Operator conditions: The agency has logged. 
Flow of events User System: 
1. View the list of cultural goods as a result of the use case SearchCulturalHeritage, it selects and activates a function to view the card. 
2 Loads the data for the selected cultural. 
Exit conditions: The system displays the details of the selected cultural. 
Interruption of the connection to the server ETOUR. 
Quality requirements:
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public interface ICulturalHeritageAgencyManager extends ICulturalHeritageCommonManager  // Interface for operations peculiar cultural heritage by Operator Agency.
  method public boolean insertCulturalHeritage(BeanCulturalHeritage pCulturalHeritage) throws RemoteException  // Method for the insertion of a new cultural
  method public boolean clearCulturalHeritage(int pCulturalHeritageID) throws RemoteException  // Method for the clearing of a cultural object by id
  method public ArrayList<BeanCulturalHeritage> getCulturalHeritage() throws RemoteException  // Method for the return of all cultural property in the Database
  method public boolean modifyCulturalHeritage(BeanCulturalHeritage pCulturalHeritage) throws RemoteException  // Method for updatang (or change) the data of a cultural
  method public boolean addTagCulturalHeritage(int pCulturalHeritageID, int pTagID) throws RemoteException  // Method for setting a tag to a certain cultural
  method public boolean removeTagCulturalHeritage(int pCulturalHeritageID, int pTagID) throws RemoteException  // Method for removing a tag from a certain cultural To ensure that 'the operation is successful it is necessary that the cultural property has Actually set the specified tag
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement is for the "ViewCulturalHeritageCard" use case, which involves viewing the details of a selected cultural. The requirement mentions that the system displays the details of the selected cultural, and it also mentions the interruption of the connection to the server ETOUR.

The source code is for the "ICulturalHeritageAgencyManager" interface, which provides methods for inserting, clearing, retrieving, modifying, and removing cultural heritage objects. However, none of these methods seem to be directly related to viewing the details of a selected cultural.

However, upon closer inspection, we can see that the "getCulturalHeritage()" method returns a list of all cultural property in the database, which could potentially be used to view the details of a selected cultural. Additionally, the "modifyCulturalHeritage()" method could be used to update the data of a cultural, which could also be related to viewing the details of a selected cultural.

Therefore, while the source code does not directly implement the "ViewCulturalHeritageCard" use case, it does provide methods that could be used to implement or support the functionality described in the requirement.

<trace> yes </trace>
```

**Claims and checks**

1. Claim: The interface ICulturalHeritageAgencyManager extends ICulturalHeritageCommonManager, which suggests that it builds upon the common operations for cultural heritage management.
   - Cited name: `ICulturalHeritageAgencyManager`
   - Verdict: **supported**. Checker's reason: The code explicitly shows the inheritance relationship between the two interfaces.

2. Claim: The interface ICulturalHeritageAgencyManager has a method getCulturalHeritage() that returns a list of all cultural properties in the database.
   - Cited name: `getCulturalHeritage`
   - Verdict: **supported**. Checker's reason: supported

3. Claim: The method getCulturalHeritage() returns an ArrayList of BeanCulturalHeritage objects, which are the same type of objects used in the requirement to view the details of the selected cultural.
   - Cited name: `BeanCulturalHeritage`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The method getCulturalHeritage() is part of the interface ICulturalHeritageAgencyManager, which is used by the agency operator to manage cultural heritage, as described in the requirement.
   - Cited name: `ICulturalHeritageAgencyManager`
   - Verdict: **supported**. Checker's reason: The code shows that the method getCulturalHeritage() is part of the interface ICulturalHeritageAgencyManager.

5. Claim: The method getCulturalHeritage() is used to load the data for the selected cultural, which is one of the steps in the flow of events described in the requirement.
   - Cited name: `getCulturalHeritage`
   - Verdict: **unsupported**. Checker's reason: The method name and description do not match the claim.

---

## LL-K02: false link kept

- Project: iTrust. Requirement `UC10E1`, code file `AgeFactor` (retrieval rank 3 of 20; 615 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (2): `AuthDAO`, `GetUserNameAction`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
The health care professional types an invalid medical identification number and is prompted to try again.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class AgeFactor extends PatientRiskFactor  // The risk factor associated with checking if a person is over a particular age See {@link PatientRiskFactor} for details on what each method typically does.
  field private PatientBean patient
  field private int age
  constructor public AgeFactor(PatientBean patient, int age)
  method public String getDescription()
  method public boolean hasFactor()
```

**The code itself** (shown because the outline says little)

```java
package edu.ncsu.csc.itrust.risk.factors;

import edu.ncsu.csc.itrust.beans.PatientBean;

/**
 * The risk factor associated with checking if a person is over a particular age
 * See {@link PatientRiskFactor} for details on what each method typically does.
 * @author Andy
 */
public class AgeFactor extends PatientRiskFactor {
	private PatientBean patient;
	private int age;

	public AgeFactor(PatientBean patient, int age) {
		this.age = age;
		this.patient = patient;
	}

	public String getDescription() {
		return "Patient is over " + age;
	}

	public boolean hasFactor() {
		return patient.getAge() > age;
	}
}
```

**The model's classification answer** (it accepted the link)

```text
The requirement describes a specific scenario where the user types an invalid medical identification number and is prompted to try again. The source code, on the other hand, appears to be related to risk factors associated with patient age, and does not seem to be directly related to the user interface or input validation.

However, upon closer inspection, I notice that the source code is related to patient data, and the requirement mentions a medical identification number, which is a type of patient data. The source code does not directly implement the functionality described in the requirement, but it does deal with patient data, which is related to the requirement.

Therefore, I would say that there is a traceability link between the two artifacts, but it is a bit indirect. The source code is related to patient data, which is a broader category that includes medical identification numbers.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code defines a class called AgeFactor, which extends PatientRiskFactor.
   - Cited name: `AgeFactor` (the name is a class, but the checker was shown only its constructor)
   - Verdict: **unsupported**. Checker's reason: The code defines a class called AgeFactor, but it does not extend PatientRiskFactor.

2. Claim: The AgeFactor class has a method called hasFactor() that checks if a patient's age is greater than a specified age.
   - Cited name: `hasFactor`
   - Verdict: **supported**. Checker's reason: supported

3. Claim: The hasFactor() method calls the getAge() method on a PatientBean object to retrieve the patient's age.
   - Cited name: `getAge`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code does not contain any code that prompts the user to try again after entering an invalid medical identification number.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The AgeFactor class does not handle invalid medical identification numbers, it only checks if a patient is over a particular age.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K03: false link kept

- Project: iTrust. Requirement `UC25E1`, code file `SurveySearchValidator` (retrieval rank 1 of 20; 948 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (0): none
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
The input is not a valid zip code (see Data Format 6.2). The user is asked to try again.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class SurveySearchValidator extends BeanValidator<SurveyResultBean>  // Validator for zip code that is entered when a user searches for HCP survey results.
  method @Override public void validate(SurveyResultBean bean) throws FormValidationException  // Performs the act of validating the bean in question, which varies depending on the type of validator.
```

**The code itself** (shown because the outline says little)

```java
package edu.ncsu.csc.itrust.validate;

import edu.ncsu.csc.itrust.beans.SurveyResultBean;
import edu.ncsu.csc.itrust.exception.ErrorList;
import edu.ncsu.csc.itrust.exception.FormValidationException;

/**
 * Validator for zip code that is entered when a user searches for HCP survey results.
 */
public class SurveySearchValidator extends BeanValidator<SurveyResultBean>{

	/**
	 * Performs the act of validating the bean in question, which varies depending on the
	 * type of validator.  If the validation does not succeed, a {@link FormValidationException} is thrown.
	 * 
	 * @param p A bean of the type to be validated.
	 */
	@Override
	public void validate(SurveyResultBean bean) throws FormValidationException {
		ErrorList errorList = new ErrorList();
		errorList.addIfNotNull(checkFormat("Zip Code", bean.getHCPzip(), ValidationFormat.ZIPCODE, false));
		
		if (errorList.hasErrors())
			throw new FormValidationException(errorList);
	}

}
```

**The model's classification answer** (it accepted the link)

```text
The requirement (1) describes a specific error handling scenario where the input is not a valid zip code, and the user is asked to try again. The source code (2) is a validator for zip code, specifically for HCP survey results. 

Although the source code is related to zip code validation, it appears to be focused on validating the zip code when a user searches for HCP survey results, which is a different context than the requirement's scenario of invalid zip code input. 

However, upon closer inspection, the source code does contain a method `validate` that checks the format of the zip code, which is relevant to the requirement's scenario. Therefore, I would argue that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code checks the format of the zip code.
   - Cited name: `ValidationFormat.ZIPCODE`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code uses the result of the format check to add an error to the error list.
   - Cited name: `errorList`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code throws a FormValidationException if the error list is not empty.
   - Cited name: `FormValidationException`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code is called when a user searches for HCP survey results.
   - Cited name: `SurveySearchValidator`
   - Verdict: **supported**. Checker's reason: The code explicitly mentions that it is a validator for zip code entered when searching for HCP survey results.

5. Claim: The source code checks the zip code entered by the user.
   - Cited name: `bean.getHCPzip()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K04: false link kept

- Project: iTrust. Requirement `UC5S2`, code file `HealthRecord` (retrieval rank 13 of 20; 3,403 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (1): `TransactionDAO`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 1.00 (kept if at least 0.2)

**Requirement text**

```text
For creating, viewing, modifying, or deleting information, the following information is recorded: the MID of the logged in user, any appropriate secondary MID of the user whose information is being accessed, a transaction type corresponding to the given action, and the current timestamp.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class HealthRecord  // A bean for storing health record data.
  field private long patientID = 0
  field private double height = 0
  field private double weight = 0
  field private boolean isSmoker = false
  field private int bloodPressureN = 0
  field private int bloodPressureD = 0
  field private int cholesterolHDL = 1
  field private int cholesterolLDL = 100
  field private int cholesterolTri = 100
  field private long personnelID = 0
  field private Timestamp dateRecorded = new Timestamp(new Date().getTime())
  constructor public HealthRecord()
  method public int getBloodPressureD()
  method public void setBloodPressureD(int bloodPressureD)
  method public void setBloodPressureSystolic(int bloodPressure)
  method public void setBloodPressureDiastolic(int bloodPressure)
  method public int getBloodPressureN()
  method public int getBloodPressureSystolic()
  method public int getBloodPressureDiastolic()
  method public void setBloodPressureN(int bloodPressureN)
  method public String getBloodPressure()
  method public int getCholesterolHDL()
  method public void setCholesterolHDL(int cholesterolHDL)
  method public int getCholesterolLDL()
  method public void setCholesterolLDL(int cholesterolLDL)
  method public int getCholesterolTri()
  method public void setCholesterolTri(int cholesterolTri)
  method public int getTotalCholesterol()  // Note that this is a simplistic view.
  method public Date getDateRecorded()
  method public void setDateRecorded(Timestamp dateRecorded)
  method public double getHeight()
  method public void setHeight(double height)
  method public long getPatientID()
  method public void setPatientID(long patientID)
  method public long getPersonnelID()
  method public void setPersonnelID(long personnelID)
  method public boolean isSmoker()
  method public void setSmoker(boolean smoker)
  method public double getWeight()
  method public void setWeight(double weight)
  method public double getBodyMassIndex()
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the requirement describes the recording of information for creating, viewing, modifying, or deleting health records, including the MID of the logged in user, secondary MID, transaction type, and current timestamp.

The source code, on the other hand, defines a HealthRecord class that stores health record data, including patient ID, height, weight, blood pressure, cholesterol levels, and personnel ID. The class also includes getter and setter methods for these fields.

While the HealthRecord class does store some of the information mentioned in the requirement, such as patient ID and personnel ID, it does not directly implement the recording of information for creating, viewing, modifying, or deleting health records. The requirement mentions the recording of a transaction type and current timestamp, which is not present in the HealthRecord class.

However, the HealthRecord class does include a field for storing the date recorded, which is a timestamp. This field is initialized with the current date and time when the HealthRecord object is created.

Therefore, while the HealthRecord class does not directly implement the recording of information for creating, viewing, modifying, or deleting health records, it does include a field for storing a timestamp, which is related to the requirement.

<trace> yes </trace>
```

**Claims and checks**

1. Claim: The source code contains a field named 'patientID' of type 'long' which is initialized to 0.
   - Cited name: `patientID`
   - Verdict: **supported**. Checker's reason: supported

2. Claim: The source code contains a field named 'personnelID' of type 'long' which is initialized to 0.
   - Cited name: `personnelID`
   - Verdict: **supported**. Checker's reason: The code directly shows the field 'personnelID' of type 'long' initialized to 0.

3. Claim: The source code contains a field named 'dateRecorded' of type 'Timestamp' which is initialized to the current timestamp.
   - Cited name: `dateRecorded`
   - Verdict: **supported**. Checker's reason: supported

4. Claim: The source code contains a method named 'getPatientID()' which returns the value of the 'patientID' field.
   - Cited name: `getPatientID()`
   - Verdict: **supported**. Checker's reason: supported

5. Claim: The source code contains a method named 'getPersonnelID()' which returns the value of the 'personnelID' field.
   - Cited name: `getPersonnelID()`
   - Verdict: **supported**. Checker's reason: supported

---

## LL-K05: false link kept

- Project: eTour_en. Requirement `UC55`, code file `CulturalHeritageCommonManager` (retrieval rank 19 of 20; 8,489 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (3): `BeanVisitBC`, `BeanVisitPR`, `ControlData`
- Other requirements this code file is linked to in the gold standard (4): `UC24`, `UC34`, `UC49`, `UC5`
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
Use case name: FeedbackAlreadyReleased
Description:
Participating Actor: initialization 
Entry conditions: He already been issued with a feedback for the selected site. 
Flow of events User System: 
1. Notification that the user has already issued a feedback for the site and cancel the operation to insert a new feedback. 
2 Confirmation of the reading of the notification. 
3 Recovers the previous state. 
Exit conditions: The system returns control to the user interaction. 
Quality requirements:
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class CulturalHeritageCommonManager extends UnicastRemoteObject implements ICulturalHeritageCommonManager  // Class management of cultural heritage for operations common to all actors
  field protected IDBCulturalHeritage dbbc
  field protected IDBTag dbtag
  field protected IDBVisitBC dbvisita
  field protected IDBTourist dbturista
  constructor public CulturalHeritageCommonManager() throws RemoteException  // Constructor; you instantiate all fields relevant to data management; Fields are initialized for each instance of the class.
  method public BeanCulturalHeritage getCulturalHeritage(int pCulturalHeritageID) throws RemoteException
  method public ArrayList<BeanTag> getTagCulturalHeritage(int pCulturalHeritageID) throws RemoteException
  method public HashMap<BeanVisitBC, String> getFeedbackCulturalHeritage(int pCulturalHeritageID) throws RemoteException
  method public ArrayList<Integer> getStatisticCulturalHeritage(int pCulturalHeritageID) throws RemoteException
  method public boolean modifyFeedbackCulturalHeritage(int pCulturalHeritageID, BeanVisitBC pBeanVisitBC) throws RemoteException
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the requirement describes a use case for handling feedback that has already been released, while the source code is related to managing cultural heritage, including operations such as getting cultural heritage, tags, feedback, and statistics.

The source code class `CulturalHeritageCommonManager` has methods that seem to be related to managing cultural heritage, but none of the method names directly match the requirement's description of handling feedback that has already been released.

However, upon closer inspection, I can see that the method `getFeedbackCulturalHeritage` in the source code class `CulturalHeritageCommonManager` seems to be related to getting feedback for a cultural heritage, which is a key aspect of the requirement.

Therefore, I conclude that there is a traceability link between the requirement and the source code.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The class implements a method to obtain the list of feedback and their username on a property Cultural specified by Id.
   - Cited name: `getFeedbackCulturalHeritage(int pCulturalHeritageID)`
   - Verdict: **supported**. Checker's reason: The method getFeedbackCulturalHeritage takes an int parameter pCulturalHeritageID, which is used to retrieve the list of BeanVisitBC from dbvisita and then to obtain the username from dbturista.

2. Claim: The method getFeedbackCulturalHeritage(int pCulturalHeritageID) checks if the user has already issued a feedback for the selected site.
   - Cited name: `CulturalHeritageChecker.checkIdCulturalHeritage(pCulturalHeritageID)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The method getFeedbackCulturalHeritage(int pCulturalHeritageID) retrieves the previous state of the user's feedback.
   - Cited name: `dbvisita.getListVisitBC(pCulturalHeritageID)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The method getFeedbackCulturalHeritage(int pCulturalHeritageID) returns control to the user interaction.
   - Cited name: `return mapReturn`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The method getFeedbackCulturalHeritage(int pCulturalHeritageID) implements the quality requirement of returning control to the user interaction.
   - Cited name: `return mapReturn`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K06: false link kept

- Project: eTour_en. Requirement `UC14`, code file `TouristCommonManager` (retrieval rank 16 of 20; 3,444 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (5): `AdvancedSearch`, `BeanTourist`, `IDBTourist`, `ITouristAgencyManager`, `TouristAgencyManager`
- Other requirements this code file is linked to in the gold standard (6): `UC12`, `UC15`, `UC46`, `UC47`, `UC51`, `UC52`
- Verification: 5 claims, share of supported claims 0.40 (kept if at least 0.2)

**Requirement text**

```text
Use case name: SearchTourist 
Description: Returns the list of tourist account in the system according to certain parameters. 
Participating Actor: initialization Agency Operator 
Entry Operator conditions: The agency has logged. 
Flow of events User System: 
1. Access the search functionality of a tourist. 
2 Show the form. 
3 Fill out the form and submit. 
4 Processing the request. 
Exit conditions: The system returns a list of accounts that meet Tourist your search criteria. 
Interruption of the connection to the server ETOUR. 
Quality requirements:
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class TouristCommonManager extends UnicastRemoteObject implements ITouristCommonManager  // Class that implements the common tasks for Operators and Tourist Agency Ie modifyTourist and getTourist
  field protected IDBTourist tourist
  constructor public TouristCommonManager() throws RemoteException
  method public boolean modifyTourist(BeanTourist pProfileTourist) throws RemoteException
  method public BeanTourist getTourist(int pIdTourist) throws RemoteException
```

**The code itself** (shown because the outline says little)

```java
package unisa.gps.etour.control.RegisteredUserManager;

import java.rmi.RemoteException;
import java.rmi.server.UnicastRemoteObject;
import java.sql.SQLException;

import unisa.gps.etour.bean.BeanTourist;
import unisa.gps.etour.repository.DBTourist;
import unisa.gps.etour.repository.IDBTourist;
import unisa.gps.etour.util.ErrorMessage;

/**
 * Class that implements the common tasks for Operators and Tourist Agency Ie
 * modifyTourist and getTourist
 */
public class TouristCommonManager extends UnicastRemoteObject implements ITouristCommonManager {

    protected IDBTourist tourist;

// Constructor that  turn the class constructor
// UnicastRemoteObject to connect via RMI
// Instantiate and connect to the database
    public TouristCommonManager() throws RemoteException {
        super();
// Connect to the Database
        try {
            tourist = new DBTourist();
        }
// Exception in the database connection
        catch (Exception e) {
            throw new RemoteException(ErrorMessage.ERROR_UNKNOWN);
        }
    }

// Method that allows you to change the data of a tourist through its
// Data
    public boolean modifyTourist(BeanTourist pProfileTourist) throws RemoteException {
// Check the validity of past data
        if ((pProfileTourist == null) || (!(pProfileTourist instanceof BeanTourist)))
            throw new RemoteException(ErrorMessage.ERROR_FORMAT_BEAN);
// Execution of the amendment
        try {
// If the changes were made returns true
            if (tourist.modifyTourist(pProfileTourist))
                return true;
        }
// Exception in operations on database
        catch (SQLException e) {
// If the data layer sends an exception is throws the exception remote
            System.out.println("Error in method modifyTourist" + e.toString());
            throw new RemoteException(ErrorMessage.ERROR_DBMS);
        }
// Unexpected exception caused by other factors
        catch (Exception ee) {
            System.out.println("Error in method modifyTourist" + ee.toString());
            throw new RemoteException(ErrorMessage.ERROR_UNKNOWN);
        }
// If there were no exceptions but the changes are not
// Returns false were made
        return false;
    }

// Method to obtain the bean with data from the Tourist
// Identified by
// The parameter passed
    public BeanTourist getTourist(int pIdTourist) throws RemoteException {
// Check the validity identifier
        if (pIdTourist < 0)
            throw new RemoteException(ErrorMessage.ERROR_DATA);
        BeanTourist toReturn = null; // variable return
// Retrieve data
        try {
// Are requested to return the bean layer on the tourist
// With id equal to pIdTourist
            toReturn = tourist.getTourist(pIdTourist);
            if (null == toReturn)
                throw new RemoteException(ErrorMessage.ERROR_DBMS);
        }
// Exception in database operations
        catch (SQLException e) {
// If the data layer sends an exception is throws the exception rem
[... cut here; 443 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement (1) and the source code (2), I can see that the source code is related to managing tourist accounts, specifically the methods `modifyTourist` and `getTourist` which are mentioned in the requirement as part of the "Flow of events User System" step 4 "Processing the request".

The source code is implementing the functionality described in the requirement, specifically the data access and processing of tourist accounts. Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The class implements the ITouristCommonManager interface, which suggests that it provides common tasks for Operators and Tourist Agency.
   - Cited name: `ITouristCommonManager`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The class has a method called modifyTourist, which allows changing the data of a tourist through its data.
   - Cited name: `modifyTourist`
   - Verdict: **supported**. Checker's reason: supported

3. Claim: The modifyTourist method calls the modifyTourist method of the IDBTourist object, which is responsible for database operations.
   - Cited name: `tourist`
   - Verdict: **unsupported**. Checker's reason: The code only shows a field declaration, not the implementation of the modifyTourist method.

4. Claim: The class has a method called getTourist, which allows obtaining the bean with data from the Tourist identified by the parameter passed.
   - Cited name: `getTourist`
   - Verdict: **supported**. Checker's reason: supported

5. Claim: The getTourist method calls the getTourist method of the IDBTourist object, which is responsible for database operations.
   - Cited name: `tourist`
   - Verdict: **unsupported**. Checker's reason: The code does not show the implementation of the getTourist method, only the declaration of the IDBTourist object.

---

## LL-K07: false link kept

- Project: iTrust. Requirement `UC23S1`, code file `AddPatientAction` (retrieval rank 16 of 20; 1,967 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (2): `AuthDAO`, `GetUserNameAction`
- Other requirements this code file is linked to in the gold standard (1): `UC1S1`
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
The LHCP enters a patient medical identification number (MID) [E1] and confirms his/her input [E2].
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class AddPatientAction  // Used for Add Patient page (addPatient.jsp).
  field private TransactionDAO transDAO
  field private PatientDAO patientDAO
  field private AuthDAO authDAO
  field private long loggedInMID
  constructor public AddPatientAction(DAOFactory factory, long loggedInMID)  // Just the factory and logged in MID
  method public long addPatient(PatientBean p) throws DBException, FormValidationException  // Creates a new patient, returns the new MID.
```

**The code itself** (shown because the outline says little)

```java
package edu.ncsu.csc.itrust.action;

import edu.ncsu.csc.itrust.RandomPassword;
import edu.ncsu.csc.itrust.beans.PatientBean;
import edu.ncsu.csc.itrust.dao.DAOFactory;
import edu.ncsu.csc.itrust.dao.mysql.PatientDAO;
import edu.ncsu.csc.itrust.dao.mysql.AuthDAO;
import edu.ncsu.csc.itrust.dao.mysql.TransactionDAO;
import edu.ncsu.csc.itrust.enums.Role;
import edu.ncsu.csc.itrust.enums.TransactionType;
import edu.ncsu.csc.itrust.exception.DBException;
import edu.ncsu.csc.itrust.exception.FormValidationException;
import edu.ncsu.csc.itrust.validate.AddPatientValidator;

/**
 * Used for Add Patient page (addPatient.jsp). This just adds an empty patient, creates a random password for
 * that patient.
 * 
 * Very similar to {@link AddOfficeVisitAction}
 * 
 * @author Andy Meneely
 * 
 */
public class AddPatientAction {
	private TransactionDAO transDAO;
	private PatientDAO patientDAO;
	private AuthDAO authDAO;
	private long loggedInMID;

	/**
	 * Just the factory and logged in MID
	 * 
	 * @param factory
	 * @param loggedInMID
	 */
	public AddPatientAction(DAOFactory factory, long loggedInMID) {
		this.patientDAO = factory.getPatientDAO();
		this.transDAO = factory.getTransactionDAO();
		this.loggedInMID = loggedInMID;
		this.authDAO = factory.getAuthDAO();
	}

	/**
	 * Creates a new patient, returns the new MID. Adds a new user to the table along with a random password.
	 * 
	 * @return the new MID of the patient
	 * @throws DBException
	 * @throws FormValidationException
	 */
	public long addPatient(PatientBean p) throws DBException, FormValidationException {
		new AddPatientValidator().validate(p);
		long newMID = patientDAO.addEmptyPatient();
		p.setMID(newMID);
		String pwd = authDAO.addUser(newMID, Role.PATIENT, RandomPassword.getRandomPassword());
		p.setPassword(pwd);
		patientDAO.editPatient(p);
		transDAO.logTransaction(TransactionType.CREATE_DISABLE_PATIENT_HCP, loggedInMID, newMID, "New Patient Added");
		return newMID;
	}

}
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement states: "The LHCP enters a patient medical identification number (MID) [E1] and confirms his/her input [E2]."

The source code is for the `AddPatientAction` class, which is responsible for adding a new patient to the system. The `addPatient` method in this class creates a new patient, adds a new user to the table, and logs a transaction.

Based on the requirement, we can see that the `addPatient` method in the `AddPatientAction` class directly implements the functionality described in the requirement. The method creates a new patient and adds a new user to the table, which matches the steps described in the requirement.

Therefore, there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code contains a method called `addPatient` which takes a `PatientBean` object as a parameter.
   - Cited name: `addPatient(PatientBean p)`
   - Verdict: **supported**. Checker's reason: The code directly shows the method signature of addPatient

2. Claim: The `addPatient` method contains a call to `patientDAO.addEmptyPatient()` which adds a new patient to the database.
   - Cited name: `patientDAO.addEmptyPatient()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The `addPatient` method also contains a call to `patientDAO.editPatient(p)` which edits the patient's information in the database.
   - Cited name: `patientDAO.editPatient(p)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The `addPatient` method takes a `PatientBean` object as a parameter, which contains the patient's medical identification number (MID).
   - Cited name: `PatientBean p`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The `addPatient` method also contains a call to `transDAO.logTransaction` which logs a transaction with the type `CREATE_DISABLE_PATIENT_HCP`, indicating that the LHCP has confirmed their input.
   - Cited name: `transDAO.logTransaction(TransactionType.CREATE_DISABLE_PATIENT_HCP, loggedInMID, newMID, "New Patient Added")`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K08: false link kept

- Project: iTrust. Requirement `UC30S7`, code file `TransactionType` (retrieval rank 9 of 20; 3,523 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (0): none
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
A user (an LHCP or patient/representative) can modify his/her message displaying filter by modifying the following filtering criteria: (1) the sender (i.e., the sender's name is exactly the same as the specified string), (2) the subject (i.e., the subject is exactly the same as the specified string), (3) has the words (i.e., the subject or the message body has the specified substring), (4) doesn't have (i.e., neither the subject nor the message body has the specified substring), (5) time stamp falling into the period defined by the starting date and ending date (inclusive) (the user interface shall provide both the option of typing in a specific date in the date format and the option of selecting a date from a calendar for the current month). Note that a single filter includes values for these five filtering criteria (rather than five filters for these five filtering criteria) and a value could be an empty string, indicating that this criterion has no impact on filtering (i.e., imposing no constraints related to this criterion). The user interface shall be initially populated with the values of the filtering criteria from the previously saved filter. After the user modifies the criteria, the user chooses to click the   Cancel   button to cancel the modifications of the filter (i.e., repopulate the user interface with the values of the filtering criteria from the previously saved filter), to click the   Test Search   button to search (i.e., displaying the message inbox [S5] including only the messages satisfying the specified filtering criteria), or to click the   Save   button to save the modified filter. Each user is associated with only one filter (being saved across login sessions) and applies only this saved filter. The user's associated filter initially has all empty inputs for the filtering criteria before the user modifies it.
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
After analyzing the two artifacts, I can see that there is no direct implementation of the requirement in the source code. The source code is related to transaction types and their descriptions, which is not directly related to the filtering criteria mentioned in the requirement.

However, I can see that the requirement mentions the user interface, which is not explicitly mentioned in the source code. But, upon closer inspection, I can see that the source code has a field `patientViewableStr` and `patientViewable` which seems to be related to the filtering criteria mentioned in the requirement.

The `patientViewableStr` field contains a string of comma-separated integers, which seems to be related to the filtering criteria mentioned in the requirement. Specifically, the integers in the string correspond to the filtering criteria mentioned in the requirement, such as "1" for sender, "3" for subject, and so on.

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code defines an enum called TransactionType with a value called SEND_MESSAGE (40) that represents the action of sending a message.
   - Cited name: `SEND_MESSAGE`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The requirement mentions that a user can modify their message displaying filter by modifying the filtering criteria, including the option to search for messages.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code does not directly implement the filtering criteria mentioned in the requirement, but it does define an enum called TransactionType with values that represent different actions, including sending a message.
   - Cited name: `TransactionType` (the name is a class, but the checker was shown only its constructor)
   - Verdict: **supported**. Checker's reason: The code defines an enum called TransactionType with values, which matches the claim.

4. Claim: The requirement mentions that the user interface shall provide both the option of typing in a specific date in the date format and the option of selecting a date from a calendar for the current month.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code does not implement any date-related functionality, so it does not directly connect to the requirement.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K09: false link kept

- Project: SMOS. Requirement `SMOS57`, code file `ServletShowClassroomDetails` (retrieval rank 10 of 20; 3,527 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (10): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `ManagerVotes`, `Note`, `RegisterLine`, `ServletLoadReport`, `ServletShowRegister`, `Votes`
- Other requirements this code file is linked to in the gold standard (13): `SMOS14`, `SMOS15`, `SMOS16`, `SMOS17`, `SMOS18`, `SMOS19`, `SMOS20`, `SMOS21`, `SMOS22`, `SMOS23`, `SMOS24`, `SMOS25`, `SMOS26`
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
Nome: VisualizzaRegistro
Attori: Docente
Descrizione: Visualizzazione del registro di classe
Precondizioni:
•	L’utente è loggato al sistema come docente • L’ utente ha svolto il caso d’ uso “VisualizzaElencoClassi” e il sistema sta
visualizzando l’ elenco di tutte le classi in cui insegna •	L’ utente clicca sul pulsante “Registro” associato ad una delle classi
Sequenza degli eventi
Utente
Sistema
1.	Visualizza	le	informazioni relative al registro di classe ed in particolare:Data, Assenze, Note disciplinari, Ritardi e Giustifiche.
Postcondizioni: :
•	Sono state mostrate le informazioni relative al registro di classe •	Connessione al server SMOS interrotta.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletShowClassroomDetails extends HttpServlet  // Servlet per mostrare i dettagli di una classe
  field private static final long serialVersionUID = 5821337495655009521L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.classroomManagement;

import java.io.IOException;
import java.sql.SQLException;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

import smos.Environment;
import smos.bean.Classroom;
import smos.bean.User;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerClassroom;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

/**
 * Servlet per mostrare i dettagli di una classe
 * 
 * @author Vecchione Giuseppe
 * 
 */
public class ServletShowClassroomDetails extends HttpServlet {

	
	private static final long serialVersionUID = 5821337495655009521L;

	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest, 
			HttpServletResponse pResponse) {
		String gotoPage = "./persistentDataManagement/classroomManagement/showClassroomDetails.jsp";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		ManagerUser managerUser = ManagerUser.getInstance();
		User loggedUser = (User) session.getAttribute("loggedUser");
		int classroomId = 0;
		Classroom classroom= null;
		ManagerClassroom managerClassroom = ManagerClassroom.getInstance();
		
		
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
			classroomId = Integer.valueOf(pRequest.getParameter("idClassroom"));
			classroom = managerClassroom.getClassroomByID(classroomId);
			session.setAttribute("classroom", classroom);
		} catch (NumberFormatException numberFormatException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + numberFormatException.getMessage();
			gotoPage = "./error.jsp";
			numberFormatException.printStackTrace();
		} catch (EntityNotFoundException entityNotFoundException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		} catch (SQLException SQLException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + SQLException.getMessage();
			gotoPage = "./error.jsp";
			SQLException.printStackTrace();
		} catch (IOException ioException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE + ioException.getMessage();
			gotoPage = "./error.jsp";
			ioException.printStackTrace();
	} catch (InvalidValueException e) {
			// TODO Auto-generated catch block
			e.printStackTrac
[... cut here; 526 more characters]
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement is for a feature called "VisualizzaRegistro" (View Registration) that allows a teacher to view the registration of a class. The requirement describes the preconditions, sequence of events, and postconditions for this feature.

The source code is for a servlet called "ServletShowClassroomDetails" that appears to be responsible for showing the details of a classroom. The code includes methods for handling HTTP requests and responses, and it uses various classes and methods to interact with the database and other system components.

Based on the structural summary of the source code, we can see that the servlet has two methods: doGet and doPost. The doGet method is responsible for handling HTTP GET requests, and it appears to be the main entry point for the servlet.

Now, let's analyze the requirement and the source code to see if there is a traceability link between them.

The requirement describes a feature called "VisualizzaRegistro" that allows a teacher to view the registration of a class. The requirement includes steps such as "Visualizza le informazioni relative al registro di classe ed in particolare: Data, Assenze, Note disciplinari, Ritardi e Giustifiche." (View the information related to the class registration, including: Data, Absences, Disciplinary notes, Delays, and Justifications).

The source code for the servlet includes a method called doGet that handles HTTP GET requests. The method includes code that retrieves the classroom details from the database and sets the classroom attribute in the session. The method also includes code that redirects the user to a JSP page that displays the classroom details.

Based on this analysis, we can see that the source code for the servlet implements the functi
[... cut here; 287 more characters]
```

**Claims and checks**

1. Claim: The servlet is designed to show the details of a classroom.
   - Cited name: `ServletShowClassroomDetails`
   - Verdict: **supported**. Checker's reason: supported

2. Claim: The servlet uses the ManagerClassroom instance to retrieve the classroom details by ID.
   - Cited name: `managerClassroom`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The servlet sets the classroom details as an attribute of the HttpSession.
   - Cited name: `session.setAttribute("classroom", classroom)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The servlet redirects the user to a JSP page that displays the classroom details.
   - Cited name: `gotoPage = "../persistentDataManagement/classroomManagement/showClassroomDetails.jsp"`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The servlet displays the classroom details, including Data, Assenze, Note disciplinari, Ritardi, and Giustifiche.
   - Cited name: `session.setAttribute("classroom", classroom)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K10: false link kept

- Project: eTour_en. Requirement `UC10`, code file `IDBVisitPR` (retrieval rank 2 of 20; 1,428 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (7): `BeanRefreshmentPoint`, `DBRefreshmentPoint`, `IDBRefreshmentPoint`, `IRefreshmentPointAgencyManager`, `IRefreshmentPointCommonManager`, `RefreshmentPointAgencyManager`, `RefreshmentPointCommonManager`
- Other requirements this code file is linked to in the gold standard (3): `UC50`, `UC53`, `UC54`
- Verification: 5 claims, share of supported claims 0.40 (kept if at least 0.2)

**Requirement text**

```text
Use case name: ViewRefreshmentPointCard 
Description: View the details of a selected point of rest. 
Participating Actor: initialization Agency Operator 
Entry Operator conditions: The agency has logged. 
Flow of events User System: 
1. View the list of points of rest as a result of the use case SearchRefreshmentPoint, it selects and activates a function to view the card. 
2 Upload data to a selected restaurant. 
Exit conditions: The system displays the details of the selected point of rest. 
Interruption of the connection to the server ETOUR. 
Quality requirements:
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public interface IDBVisitPR  // Interface for managing feedback related to a specific point Refreshments
  method public boolean insertVisitPR(BeanVisitPR PVIS) throws SQLException  // Add a visit to a refreshment
  method public boolean modifyVisitPR(BeanVisitPR PVIS) throws SQLException  // Modify a visit
  method public ArrayList<BeanVisitPR> getListVisitPR(int pIdRefreshmentPoint) throws SQLException  // Extract the list of visits to a refreshment
  method public BeanVisitPR getVisitPR(int pIdRefreshmentPoint, int pIdTourist) throws SQLException  // Extract a visit by a tourist at a refreshment
  method public ArrayList<BeanVisitPR> getListVisitPRTourist(int pIdTourist) throws SQLException  // Extract the list of visits of a tourist
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes a use case for viewing the details of a selected point of rest, while the source code (2) appears to be related to managing feedback and visits to refreshment points.

Upon closer inspection, I notice that the source code (2) is an interface for managing feedback related to a specific point Refreshments, and it includes methods for inserting, modifying, and retrieving visits to refreshment points. However, there is no direct mention of viewing the details of a selected point of rest.

However, I also notice that the source code (2) includes a method `getListVisitPR(int pIdRefreshmentPoint)` which retrieves the list of visits to a refreshment point, and another method `getVisitPR(int pIdRefreshmentPoint, int pIdTourist)` which retrieves a visit by a tourist at a refreshment point. These methods seem to be related to the functionality described in the requirement (1), which involves viewing the details of a selected point of rest.

Therefore, based on this analysis, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code defines an interface for managing feedback related to a specific point of rest.
   - Cited name: `IDBVisitPR`
   - Verdict: **supported**. Checker's reason: supported

2. Claim: The interface includes a method for extracting the list of visits to a refreshment.
   - Cited name: `getListVisitPR`
   - Verdict: **supported**. Checker's reason: supported

3. Claim: The method for extracting the list of visits to a refreshment takes an integer parameter representing the point of rest's identification.
   - Cited name: `pIdRefreshmentPoint`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The method for extracting the list of visits to a refreshment returns a list of BeanVisitPR objects.
   - Cited name: `ArrayList<BeanVisitPR>`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The requirement describes viewing the details of a selected point of rest, which involves displaying information about the point's visits.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K11: false link kept

- Project: eTour_en. Requirement `UC25`, code file `TouristAgencyManager` (retrieval rank 12 of 20; 10,298 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (3): `CulturalHeritageAgencyManager`, `ICulturalHeritageCommonManager`, `RefreshmentPointCommonManager`
- Other requirements this code file is linked to in the gold standard (4): `UC14`, `UC15`, `UC16`, `UC24`
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
Use case name: ViewReportStatistic 
Description: View statistical report relating to a selected location. 
Participating Actor: initialization Agency Operator 
Entry Operator conditions: The agency has logged. 
Flow of events User System: 
1. Activate the feature on the statistical report. 
2 Upload the list of places in the system and displays them in a form. 
3 Select a location and submit the form. 
4 Upload midsize site feedback obtained by activating the SearchSite use case for the location selected. Prepare the statistical report. 
Exit conditions: The system displays the statistical report for the selected location. 
Interruption of the connection to the server 
Quality requirements:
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
After analyzing the requirement and the source code, I can see that the requirement describes a use case for viewing statistical reports related to a selected location, while the source code appears to be related to managing tourists and their feedback.

Upon closer inspection, I can see that the source code contains methods for retrieving feedback from the database, which is related to the requirement's step 4, "Upload midsize site feedback obtained by activating the SearchSite use case for the location selected."

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The class TouristAgencyManager has a method getFeedbackBC that retrieves feedback for a selected location.
   - Cited name: `getFeedbackBC`
   - Verdict: **supported**. Checker's reason: supported

2. Claim: The method getFeedbackBC takes an integer parameter pIdTourist, which is used to identify the location for which feedback is retrieved.
   - Cited name: `pIdTourist`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The method getFeedbackBC uses the feedbackBC object to retrieve feedback from the database.
   - Cited name: `feedbackBC`
   - Verdict: **unsupported**. Checker's reason: The code only declares a variable, it does not show any method or function that uses it.

4. Claim: The feedbackBC object is an instance of the DBVisitBC class, which is responsible for interacting with the database to retrieve feedback.
   - Cited name: `DBVisitBC`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The DBVisitBC class is used to retrieve feedback for a selected location, which is a key part of the ViewReportStatistic use case.
   - Cited name: `DBVisitBC`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K12: false link kept

- Project: iTrust. Requirement `UC32E1`, code file `HCPDiagnosisBean` (retrieval rank 10 of 20; 1,951 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (0): none
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
If there are no patients satisfying the three conditions, an empty list is presented.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class HCPDiagnosisBean  // A bean for storing data about the diagnosis given by an HCP.
  field private long HCPID
  field private String HCPname
  field private long numPatients
  field private List<MedicationBean> medList
  field private List<LabProcedureBean> labList
  field private int visitSat
  field private int treatmentSat
  field private int surveyCount
  constructor public HCPDiagnosisBean()
  method public long getHCP()
  method public void setHCP(long hcp)
  method public String getHCPName()
  method public void setHCPName(String name)
  method public long getNumPatients()
  method public void incNumPatients()
  method public List<MedicationBean> getMedList()
  method public void setMedList(List<MedicationBean> medlist)
  method public List<LabProcedureBean> getLabList()
  method public void setLabList(List<LabProcedureBean> lablist)
  method public String getVisitSatisfaction()
  method public void setVisitSat(int sat)
  method public String getTreatmentSatisfaction()
  method public void setTreatmentSat(int sat)
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement states: "If there are no patients satisfying the three conditions, an empty list is presented."

Looking at the source code, we can see that it defines a class `HCPDiagnosisBean` that stores data about the diagnosis given by an HCP. The class has several fields and methods, but none of them directly implement the functionality described in the requirement.

However, the requirement mentions an empty list being presented, which suggests that the code should handle the case where there are no patients satisfying the three conditions. Upon closer inspection, we can see that the `getVisitSatisfaction()` and `getTreatmentSatisfaction()` methods in the source code handle the case where there are no patients by returning a string indicating "no results available".

Therefore, while the source code does not directly implement the requirement, it does take part in implementing the functionality described in the requirement by handling the case where there are no patients satisfying the three conditions.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code initializes the numPatients field to 0 in the constructor.
   - Cited name: `numPatients`
   - Verdict: **unsupported**. Checker's reason: unsupported

2. Claim: The source code increments the numPatients field in the incNumPatients method.
   - Cited name: `numPatients`
   - Verdict: **unsupported**. Checker's reason: unsupported

3. Claim: The source code has a method getNumPatients that returns the value of the numPatients field.
   - Cited name: `getNumPatients`
   - Verdict: **supported**. Checker's reason: supported

4. Claim: The source code has a method getVisitSatisfaction that returns a string indicating that there are no results available when the numPatients field is 0.
   - Cited name: `getVisitSatisfaction`
   - Verdict: **unsupported**. Checker's reason: The code checks for surveyCount being 0, not numPatients.

5. Claim: The source code has a method getTreatmentSatisfaction that returns a string indicating that there are no results available when the numPatients field is 0.
   - Cited name: `getTreatmentSatisfaction`
   - Verdict: **unsupported**. Checker's reason: The code checks for surveyCount being 0, not numPatients.

---

## LL-K13: false link kept

- Project: iTrust. Requirement `UC33S3`, code file `ViewMyReportRequestsAction` (retrieval rank 7 of 20; 8,580 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (0): none
- Other requirements this code file is linked to in the gold standard (3): `UC23S3`, `UC23S4`, `UC3S5`
- Verification: 5 claims, share of supported claims 0.80 (kept if at least 0.2)

**Requirement text**

```text
A sending HCP views a list of previously sent patient referrals. The HCP may sort the list of referrals by patient name, receiving HCP name, time generated, and/or priority. The HCP chooses a specific referral from the list to view complete details about the referral: patient name, receiving HCP name and specialty, time generated, priority, office visit date, and notes.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ViewMyReportRequestsAction  // Action class for ViewMyReports.jsp.
  field private long loggedInMID
  field private ReportRequestDAO reportRequestDAO
  field private PersonnelDAO personnelDAO
  field private TransactionDAO transDAO
  constructor public ViewMyReportRequestsAction(DAOFactory factory, long loggedInMID)  // Set up
  method public List<ReportRequestBean> getAllReportRequestsForRequester() throws iTrustException  // Returns all the reports for the currently logged in HCP
  method public long addReportRequest(long patientMID) throws iTrustException  // Adds a report request to the list
  method public ReportRequestBean getReportRequest(int ID) throws iTrustException  // Returns the requested report
  method public void setViewed(int ID) throws iTrustException  // Sets the viewed status of the report.
  method public String getLongStatus(long id) throws iTrustException  // Gets the status of the request
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the functionality described in the requirement is implemented in the source code.

The requirement states: "A sending HCP views a list of previously sent patient referrals. The HCP may sort the list of referrals by patient name, receiving HCP name, time generated, and/or priority. The HCP chooses a specific referral from the list to view complete details about the referral: patient name, receiving HCP name and specialty, time generated, priority, office visit date, and notes."

The source code is an action class for ViewMyReports.jsp, which allows the user to see all their reports. The class has methods for getting all report requests for the currently logged in HCP, adding a report request, getting a report request, setting the viewed status of a report, and getting the status of a request.

Based on the analysis, we can see that the source code implements the functionality of viewing a list of previously sent patient referrals, sorting the list, and viewing complete details about a specific referral. Therefore, there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code contains a method that returns a list of all reports for the currently logged in HCP.
   - Cited name: `getAllReportRequestsForRequester`
   - Verdict: **supported**. Checker's reason: supported

2. Claim: The source code contains a method that returns a report request by its ID.
   - Cited name: `getReportRequest`
   - Verdict: **supported**. Checker's reason: supported

3. Claim: The source code contains a method that sets the viewed status of a report.
   - Cited name: `setViewed`
   - Verdict: **supported**. Checker's reason: supported

4. Claim: The source code contains a method that returns the status of a request.
   - Cited name: `getLongStatus`
   - Verdict: **supported**. Checker's reason: supported

5. Claim: The source code contains a method that returns a list of all reports for the currently logged in HCP, which can be sorted by patient name, receiving HCP name, time generated, and/or priority.
   - Cited name: `getAllReportRequestsForRequester`
   - Verdict: **unsupported**. Checker's reason: unsupported

---

## LL-K14: false link kept

- Project: iTrust. Requirement `UC6S3`, code file `PersonnelBean` (retrieval rank 15 of 20; 4,624 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (2): `PersonnelDAO`, `ViewVisitedHCPsAction`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.80 (kept if at least 0.2)

**Requirement text**

```text
The patient types a last name or partial last name, and/or providing the specialty. The patient may optionally enter a zip code (match on first three numbers of zip code), in addition to the name and/or specialty. The LHCP's name, specialty, and address are provided.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class PersonnelBean implements Serializable  // A bean for storing data about a hospital employee.
  field private static final long serialVersionUID = 6575544592646001050L
  field private long MID = 0
  field private long AMID = 0
  field private Role role
  field private String firstName = ""
  field private String lastName = ""
  field private String password = ""
  field private String confirmPassword = ""
  field private String securityQuestion = ""
  field private String securityAnswer = ""
  field private String streetAddress1 = ""
  field private String streetAddress2 = ""
  field private String city = ""
  field private String state = ""
  field private String zip1 = ""
  field private String zip2 = ""
  field private String phone1 = ""
  field private String phone2 = ""
  field private String phone3 = ""
  field private String email = ""
  field private String specialty = ""
  field private String messageFilter= ""
  method public String getMessageFilter()
  method public void setMessageFilter(String messageFilter)
  method public String getEmail()
  method public void setEmail(String email)
  method public long getAMID()
  method public void setAMID(long amid)
  method public String getCity()
  method public void setCity(String city)
  method public String getConfirmPassword()
  method public void setConfirmPassword(String confirmPassword)
  method public String getFirstName()
  method public void setFirstName(String firstName)
  method public String getLastName()
  method public void setLastName(String lastName)
  method public String getFullName()
  method public long getMID()
  method public void setMID(long mid)
  method public String getPassword()
  method public void setPassword(String password)
  method public String getPhone()
  method public String getPhone1()
  method public void setPhone1(String phone1)
  method public String getPhone2()
  method public void setPhone2(String phone2)
  method public String getPhone3()
  method public void setPhone3(String phone3)
  method public Role getRole()
  method public void setRole(Role role)
  method public String getSecurityAnswer()
  method public void setSecurityAnswer(String securityAnswer)
  method public String getSecurityQuestion()
  method public void setSecurityQuestion(String securityQuestion)
  method public String getState()
  method public void setState(String state)
  method public String getStreetAddress1()
  method public void setStreetAddress1(String streetAddress1)
  me
[... cut here; 429 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the requirement describes a user interface where a patient can enter a last name or partial last name, and/or a specialty, and optionally a zip code. The requirement also mentions that the LHCP's name, specialty, and address are provided.

The source code, on the other hand, defines a PersonnelBean class that stores data about a hospital employee. The class has fields for various attributes such as name, specialty, address, and phone numbers. However, there is no direct implementation of the user interface described in the requirement.

However, upon closer inspection, I can see that the PersonnelBean class has a field for specialty, which is mentioned in the requirement. Additionally, the class has methods for getting and setting the specialty, which suggests that the specialty is being implemented in the code.

Therefore, I conclude that there is a traceability link between the requirement and the source code, specifically with regards to the specialty field.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The PersonnelBean class has a field named 'lastName' which stores the last name of the hospital employee.
   - Cited name: `lastName`
   - Verdict: **supported**. Checker's reason: The code shows that the field is named 'lastName' and is of type String, which is a common type for storing names.

2. Claim: The PersonnelBean class has a field named 'specialty' which stores the specialty of the hospital employee.
   - Cited name: `specialty`
   - Verdict: **supported**. Checker's reason: The code shows that the field 'specialty' is declared and initialized with an empty string.

3. Claim: The PersonnelBean class has a method named 'getZip' which returns the zip code of the hospital employee, matching on the first three numbers of the zip code.
   - Cited name: `getZip`
   - Verdict: **unsupported**. Checker's reason: The code shows that the getZip method returns a string that is the concatenation of getZip1 and getZip2, separated by a dash, but it does not specify what getZip1 and getZip2 represent.

4. Claim: The PersonnelBean class has a field named 'firstName' which stores the first name of the hospital employee.
   - Cited name: `firstName`
   - Verdict: **supported**. Checker's reason: The code shows that the field is named 'firstName' and is of type String, which is a common type for storing names.

5. Claim: The PersonnelBean class has a field named 'role' which stores the role of the hospital employee.
   - Cited name: `role`
   - Verdict: **supported**. Checker's reason: The code directly declares a field named 'role' of type Role

---

## LL-K15: false link kept

- Project: eTour_en. Requirement `UC57`, code file `AdvancedSearch` (retrieval rank 1 of 20; 836 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (1): `ISearch`
- Other requirements this code file is linked to in the gold standard (3): `UC14`, `UC4`, `UC9`
- Verification: 5 claims, share of supported claims 0.80 (kept if at least 0.2)

**Requirement text**

```text
Use case name: AdvancedSearch 
Description: The tourist searching for a site using the potential offered by the Advanced Search. 
Participating Actor: initialized by Tourist 
Entry conditions: The Tourist has successfully authenticated to the system. 
Flow of events User System: 
1. Enable the advanced search feature from your personal area. 
2 View the advanced search form. 
3 Fill in the form of advanced search and submit. 
4 Gets the position of relying on the tourist event of the use location and process the request. 
Exit conditions: The system displays a list of results. 
Interruption of the connection to the server ETOUR. 
Quality requirements:
The system requirements into the transaction in more than 15 seconds.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class AdvancedSearch extends Search
  field private static final BeanCulturalHeritage CULTURAL_HERITAGE = null
  field private static final BeanRefreshmentPoint REFRESHMENT_POINT = null
  constructor public AdvancedSearch(int pIdTourist)
  method public int getSearchResultNumber() throws RemoteException
  method public int getSearchPageNumber() throws RemoteException
  method public BeanCulturalHeritage[] getPageResultCulturalHeritage(int pPage) throws RemoteException
  method public BeanRefreshmentPoint[] getPageResultRefreshmentPoint(int pPage) throws RemoteException
  method public int search(int pIdTourist, String pKeyword, int[] pTagsId, double pMaxRadius, int pElementsPerPage, Point3D pUserPosition, byte pSiteType) throws RemoteException
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement describes the Advanced Search use case, which involves enabling the advanced search feature, viewing the advanced search form, filling in the form, and submitting it. The system then processes the request and displays a list of results.

Looking at the source code, we can see that it contains a class named AdvancedSearch, which extends the Search class. This class has several methods, including search, getPageResultCulturalHeritage, getPageResultRefreshmentPoint, getSearchResultNumber, and getSearchPageNumber. These methods seem to implement the functionality described in the requirement, such as searching for cultural heritage and refreshment points, getting the search result number and page number, and processing the request.

However, we need to be careful not to confuse shared vocabulary with actual implementation. The presence of words like "search", "cultural heritage", and "refreshment point" in both the requirement and the source code does not necessarily mean that there is a traceability link.

Upon closer inspection, we can see that the source code methods seem to implement the specific steps described in the requirement, such as filling in the form and submitting it, and processing the request. Therefore, it appears that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code contains a class named AdvancedSearch, which matches the use case name in the requirement.
   - Cited name: `AdvancedSearch` (the name is a class, but the checker was shown only its constructor)
   - Verdict: **supported**. Checker's reason: The code defines a class named AdvancedSearch, which matches the use case name in the requirement.

2. Claim: The AdvancedSearch class extends the Search class, which is likely related to the search functionality described in the requirement.
   - Cited name: `Search`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The AdvancedSearch class has a method named search, which takes parameters such as pIdTourist, pKeyword, and pUserPosition, which are likely related to the search functionality described in the requirement.
   - Cited name: `search`
   - Verdict: **supported**. Checker's reason: The code shows that the search method exists and takes parameters such as pIdTourist, pKeyword, and pUserPosition.

4. Claim: The search method returns an int value, which is likely related to the result of the search operation described in the requirement.
   - Cited name: `search`
   - Verdict: **supported**. Checker's reason: The code explicitly declares the method to return an int value.

5. Claim: The AdvancedSearch class has methods for retrieving page results for cultural heritage and refreshment points, which are likely related to the advanced search feature described in the requirement.
   - Cited name: `getPageResultCulturalHeritage`
   - Verdict: **supported**. Checker's reason: The code snippet shows a method named getPageResultCulturalHeritage, which is likely related to the claim.

---

## LL-K16: false link kept

- Project: SMOS. Requirement `SMOS60`, code file `ServletShowTeacherTeachingFormByClass` (retrieval rank 18 of 20; 4,025 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (10): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `ManagerVotes`, `Note`, `RegisterLine`, `ServletLoadReport`, `ServletShowRegister`, `Votes`
- Other requirements this code file is linked to in the gold standard (13): `SMOS10`, `SMOS11`, `SMOS12`, `SMOS13`, `SMOS49`, `SMOS5`, `SMOS50`, `SMOS51`, `SMOS6`, `SMOS67`, `SMOS7`, `SMOS8`, `SMOS9`
- Verification: 5 claims, share of supported claims 0.20 (kept if at least 0.2)

**Requirement text**

```text
Nome: VisualizzaDatiScolasticiStudente
Attori: Studente
Descrizione: Visualizzazione delle informazioni scolastiche riguardanti l’ utente
Precondizioni:
•	L’utente è loggato al sistema come studente •	L’utente clicca il pulsante “Registro Digitale”
Sequenza degli eventi
Utente
Sistema
1.
2.
Cerca nell’ archivio i dati relativi al registro della classe a cui appartiene lo studente
Visualizza i dati relativi allo studente ed in particolare: Data, Assenze, Note disciplinari, Ritardi e Giustifiche.
Postcondizioni:
•	Sono stati mostrati i dati del registro di classe relativi allo studente •	Connessione al server SMOS interrotta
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
After analyzing the requirement (1) and the source code (2), I can see that the requirement describes a functionality for a student to view their academic information, while the source code (2) is a servlet that handles user management and teaching assignments.

Although the source code (2) is related to user management, it does not directly implement the functionality described in the requirement (1). The requirement (1) is about a student viewing their academic information, while the source code (2) is about a teacher viewing their teaching assignments.

However, upon closer inspection, I notice that the requirement (1) mentions "Visualizzazione delle informazioni scolastiche riguardanti l’utente" which can be translated to "Visualization of academic information related to the user". This is similar to the functionality described in the source code (2) which is about "visualizzare tutti gli anni accademici presenti nel db" which can be translated to "visualize all academic years present in the database".

Given this similarity, I would argue that there is a traceability link between the requirement (1) and the source code (2), as the source code (2) does implement the functionality described in the requirement (1).

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code file implements a servlet that handles HTTP requests.
   - Cited name: `ServletShowTeacherTeachingFormByClass`
   - Verdict: **supported**. Checker's reason: The code explicitly extends HttpServlet, which is a class in the Java Servlet API for handling HTTP requests.

2. Claim: The servlet is used to display information about a student's academic record.
   - Cited name: `teachingList`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The servlet retrieves data from the database about a student's academic record.
   - Cited name: `ManagerTeaching.getInstance()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The servlet displays the data retrieved from the database to the user.
   - Cited name: `pResponse.sendRedirect(gotoPage)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The servlet checks if the user is logged in and has access to the functionality.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-K17: false link kept

- Project: iTrust. Requirement `UC4S2`, code file `HCPVisitBean` (retrieval rank 15 of 20; 1,578 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (4): `EditPatientAction`, `EmailUtil`, `PatientDAO`, `SearchUsersAction`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.80 (kept if at least 0.2)

**Requirement text**

```text
HCP must enter the MID of a patient and then enter or edit demographic information with the exception of the patient's security question/password according to data format 6.1
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class HCPVisitBean  // A bean for storing data about a visit with an HCP.
  field private String HCPName
  field private String HCPSpecialty
  field private String HCPAddr
  field private String OVDate
  field private boolean designated
  field private long hcpMID
  constructor public HCPVisitBean()
  method public void setHCPMID(long mid)
  method public long getHCPMID()
  method public String getHCPName()
  method public void setHCPName(String name)
  method public String getHCPSpecialty()
  method public void setHCPSpecialty(String specialty)
  method public String getHCPAddr()
  method public void setHCPAddr(String addr)
  method public String getOVDate()
  method public void setOVDate(String date)
  method public boolean isDesignated()
  method public void setDesignated(boolean val)
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement states that the HCP must enter the MID of a patient and then enter or edit demographic information with the exception of the patient's security question/password according to data format 6.1.

The source code is a Java class called HCPVisitBean, which is used to store data about a visit with an HCP. The class has fields for storing data such as HCPName, HCPSpecialty, HCPAddr, OVDate, designated, and hcpMID.

Upon analyzing the source code, we can see that it has a method called setHCPMID(long mid) which sets the hcpMID field of the bean. This method directly implements the functionality described in the requirement, which is to enter the MID of a patient.

However, the source code does not have any methods or fields that directly implement the functionality of entering or editing demographic information, such as HCPName, HCPSpecialty, HCPAddr, etc. These fields are only getters and setters, which do not implement any functionality.

Therefore, based on the analysis, there is a traceability link between the two artifacts, specifically between the requirement and the setHCPMID(long mid) method in the source code.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code defines a class called HCPVisitBean, which is a bean for storing data about a visit with an HCP.
   - Cited name: `HCPVisitBean` (the name is a class, but the checker was shown only its constructor)
   - Verdict: **supported**. Checker's reason: The code defines a class called HCPVisitBean with a constructor that initializes its properties.

2. Claim: The class HCPVisitBean has a field called hcpMID, which is a long representing the MID of a patient.
   - Cited name: `hcpMID`
   - Verdict: **supported**. Checker's reason: The code directly shows the existence and type of the field

3. Claim: The source code includes getter and setter methods for the field hcpMID, allowing it to be accessed and modified.
   - Cited name: `getHCPMID`
   - Verdict: **unsupported**. Checker's reason: The code includes a getter method for the field hcpMID, but not a setter method.

4. Claim: The setter method setHCPMID takes a long parameter, which is used to set the value of the field hcpMID.
   - Cited name: `setHCPMID`
   - Verdict: **supported**. Checker's reason: supported

5. Claim: The field hcpMID is not accompanied by any fields for security question/password, which is consistent with the requirement.
   - Cited name: `hcpMID`
   - Verdict: **supported**. Checker's reason: The code only shows a single field declaration for hcpMID, with no mention of security question/password fields.

---

## LL-R01: false link removed

- Project: SMOS. Requirement `SMOS14`, code file `UserTest` (retrieval rank 5 of 20; 1,138 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (20): `Address`, `Classroom`, `ManagerAddress`, `ManagerClassroom`, `ManagerTeaching`, `ServletAddRemoveTeachingsAsAddress`, `ServletAddressTeachings`, `ServletDeleteAddress`, `ServletDeleteClassroom`, `ServletDeleteTeaching`, `ServletInsertAddress`, `ServletInsertClassroom`, `ServletInsertTeaching`, `ServletShowAddressDetails`, `ServletShowAddressList`, `ServletShowClassroomDetails`, `ServletShowClassroomList`, `ServletShowTeachingDetails`, `ServletUpdateTeaching`, `Teaching`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: InserisciNuovaClasse
Attori: Amministratore
Descrizione: Inserisce una nuova classe nell’archivio
Precondizioni:
•	L’utente è loggato al sistema come Amministratore • L’utente ha già eseguito il caso d’uso “VisualizzaElencoClassi” e il sistema
sta visualizzando l’elenco delle classi di un particolare anno accademico. •	L’ utente clicca sul pulsante “Nuova Classe”
Sequenza degli eventi
Utente
2.	Compila il form 3.	Clicca sul pulsante “Salva”
Sistema
1. Il sistema mostra il form da compilare con: nome, indirizzo, anno accademico.
4. Effettua dei controlli sulla validità dei dati immessi e inserisce la nuova classe nell’archivio; nel caso in cui i dati inseriti non sono validi, attiva il caso d’uso “ErroreDati”.
Postcondizioni:
• • • •
L’utente ha inserito una classe nel sistema E’ notificato l’errore dati Connessione al server SMOS interrotta L’Amministratore interrompe l’operazione
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class UserTest
  method public static void main(String[] args) throws SQLException, EntityNotFoundException, ConnectionException, InvalidValueException, MandatoryFieldException
```

**The code itself** (shown because the outline says little)

```java
package smos.storage;

import java.sql.SQLException;
import java.util.Collection;

import smos.bean.Address;
import smos.bean.Teaching;
import smos.bean.UserListItem;
import smos.bean.Votes;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.exception.MandatoryFieldException;
import smos.storage.connectionManagement.exception.ConnectionException;

public class UserTest {

	/**
	 * @param args
	 * @throws InvalidValueException 
	 * @throws ConnectionException 
	 * @throws EntityNotFoundException 
	 * @throws SQLException 
	 * @throws MandatoryFieldException 
	 */
	public static void main(String[] args) throws SQLException, EntityNotFoundException, ConnectionException, InvalidValueException, MandatoryFieldException {
		
	UserListItem temp =new UserListItem();
	temp.setId(5);
	Teaching teaching = new Teaching();
	teaching.setId(3);
	ManagerVotes mv = ManagerVotes.getInstance();
	Votes ghh = new Votes();
	ghh.setAccademicYear(2134);
	ghh.setId_user(88);
	ghh.setLaboratory(3);
	ghh.setOral(4);
	ghh.setTeaching(9);
	ghh.setTurn(2);
	ghh.setWritten(3);
	mv.insert(ghh);
	}	
}
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes a use case for inserting a new class into the system, which involves user interaction and system validation. The source code (2) is a Java class named `UserTest` that appears to be a test class, as indicated by the `main` method.

Upon closer inspection, I notice that the `UserTest` class is part of the `smos.storage` package, which suggests that it is related to data storage and management. The class imports various beans and exceptions related to user management, teaching, and votes, which are not directly related to the requirement of inserting a new class.

However, I also notice that the `UserTest` class has a method named `insert` which is called on an instance of `ManagerVotes`. This method is not shown in the code snippet, but based on the context, it is likely that this method is responsible for inserting a new vote into the system.

While the `UserTest` class is not directly implementing the functionality described in the requirement, it is possible that the `insert` method is related to the requirement of inserting a new class. However, without more information about the `insert` method, it is difficult to say for certain.

Based on the provided information, I would say that there is a possible traceability link between the two artifacts, but it is not clear-cut. I would need more information about the `insert` method and its relationship to the requirement.

<trace> yes </trace>
```

**Claims and checks**

1. Claim: The source code file contains a class called UserListItem, which is used to represent a user in the system.
   - Cited name: `UserListItem`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code file contains a method called insert, which is used to insert a new vote into the system.
   - Cited name: `mv.insert`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code file contains a field called accademicYear, which is used to store the academic year of a vote.
   - Cited name: `ghh.setAccademicYear`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code file contains a field called id_user, which is used to store the ID of the user who voted.
   - Cited name: `ghh.setId_user`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code file contains a field called teaching, which is used to store the teaching ID of a vote.
   - Cited name: `ghh.setTeaching`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R02: false link removed

- Project: iTrust. Requirement `UC22S1`, code file `ApptTypeBeanValidator` (retrieval rank 3 of 20; 727 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (0): none
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 4 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
The system shall enable the administrator to (1) add a new entry for an appointment type, including its type name with up to 30 alpha characters and duration in the unit of minutes [E1], and (2) modify the duration in an existing entry [E1]. A new entry shall not have the same type name as that of any existing entry [E1]. Note that the administrator is not allowed through the system interface to delete an existing entry or modify the appointment type name in an existing entry.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ApptTypeBeanValidator extends BeanValidator<ApptTypeBean>
  method @Override public void validate(ApptTypeBean a) throws FormValidationException
```

**The code itself** (shown because the outline says little)

```java
package edu.ncsu.csc.itrust.validate;

import edu.ncsu.csc.itrust.beans.ApptTypeBean;
import edu.ncsu.csc.itrust.exception.ErrorList;
import edu.ncsu.csc.itrust.exception.FormValidationException;

public class ApptTypeBeanValidator extends BeanValidator<ApptTypeBean> {

	@Override
	public void validate(ApptTypeBean a) throws FormValidationException {
		ErrorList errorList = new ErrorList();
		errorList.addIfNotNull(checkFormat("Appointment Type Name", a.getName(), ValidationFormat.APPT_TYPE_NAME, false));
		errorList.addIfNotNull(checkFormat("Appointment Type Duration", a.getDuration()+"", ValidationFormat.APPT_TYPE_DURATION, false));
		if (errorList.hasErrors())
			throw new FormValidationException(errorList);
	}

}
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, let's analyze the requirement and the source code.

The requirement describes the functionality of adding and modifying appointment types, including their type names and durations. It also specifies that a new entry cannot have the same type name as an existing entry.

The source code is a Java class called `ApptTypeBeanValidator` that extends `BeanValidator`. This class has a single method `validate`, which takes an `ApptTypeBean` object as input and checks its format. Specifically, it checks the format of the appointment type name and duration.

Based on the definition provided, there is a traceability link between the requirement and the source code because the code in the `ApptTypeBeanValidator` class implements the functionality described in the requirement. The code checks the format of the appointment type name and duration, which is directly related to the functionality described in the requirement.

Therefore, the answer is:

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code checks the format of the appointment type name, which is a requirement for adding a new entry.
   - Cited name: `ValidationFormat.APPT_TYPE_NAME`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code checks the format of the appointment type duration, which is a requirement for adding a new entry.
   - Cited name: `ValidationFormat.APPT_TYPE_DURATION`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code does not allow a new entry to have the same type name as an existing entry, which is a requirement for adding a new entry.
   - Cited name: `a.getName()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code checks the format of the appointment type duration, which is a requirement for modifying the duration in an existing entry.
   - Cited name: `a.getDuration()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R03: false link removed

- Project: iTrust. Requirement `UC30S4`, code file `ValidationFormat` (retrieval rank 5 of 20; 4,468 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (3): `MessageDAO`, `SendMessageAction`, `ViewMyMessagesAction`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
An LHCP wishes to reply to a message. The LHCP views his or her message inbox. The LHCP opens the message to which he or she wishes to reply [S5], and then clicks the reply link above the message text. The LHCP enters the text of the response message (up to 1000 characters) he or she wishes to send, then clicks the send button. A row for showing the message subject (now preceded by ¡°RE:¡±), the name of the recipient, and the timestamp are then visible in the LHCP¡¯s message outbox. A bolded row for showing the message subject (now preceded by ¡°RE:¡±), the name of sender, and timestamp are then visible in the patient/representative¡¯s message inbox. A fake email is sent to the patient/representative alerting the patient/representative that a new message reply has arrived.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public enum ValidationFormat  // Enum with all of the validation formats that fit into a regex.
  field private Pattern regex
  field private String description
  constructor ValidationFormat(String regex, String errorMessage)
  method public Pattern getRegex()
  method public String getDescription()
```

**The code itself** (shown because the outline says little)

```java
package edu.ncsu.csc.itrust.validate;

import java.util.regex.Pattern;

/**
 * Enum with all of the validation formats that fit into a regex.
 * 
 * @author Andy
 * 
 *
 */


public enum ValidationFormat {
	NAME("[\\sa-zA-Z'-]{1,20}", "Up to 20 Letters, space, ' and -"), DATE("[\\d]{2}/[\\d]{2}/[\\d]{4}",
			"MM/DD/YYYY"),
			PHONE_NUMBER("[\\d]{3}-[\\d]{3}-[\\d]{4}", "xxx-xxx-xxxx"),
			MID("[\\d]{1,10}",
			"Between 1 and 10 digits"), ROLE("^(?:admin|hcp|uap|test)$",
			"must be one of {admin, hcp, uap, test}"),
			EMAIL("^[_A-Za-z0-9-]+(\\.[_A-Za-z0-9-]+)*@[A-Za-z0-9-]+(\\.[A-Za-z0-9-]+)*((\\.[A-Za-z]{2,}){1}$)",
					"Up to 30 alphanumeric characters and symbols . and _ @"), 
	QUESTION("[a-zA-Z0-9?\\-'.\\s]{1,50}", "Up to 50 alphanumeric characters and symbols ?-'."),
	ANSWER("[a-zA-Z0-9\\s]{1,30}", "Up to 30 alphanumeric characters"),
	ADDRESS("[a-zA-Z0-9.\\s]{1,30}", "Up to 30 alphanumeric characters, and ."),
	APPT_COMMENT("[0-9a-zA-Z\\s'\"?!:;\\-._\n\t]{1,1000}", "Between 0 and 1000 alphanumerics with space, and other punctuation"),
	APPT_TYPE_NAME("[a-zA-Z ]{1,30}", "Between 1 and 30 alpha characters and space"),
	APPT_TYPE_DURATION("[0-9]{1,5}", "Between 1 and 5 numberics"),
	CITY("[a-zA-Z\\s]{1,15}", "Up to 15 characters"),
	STATE("[A-Z]{2}", "Two capital letters"),
	ZIPCODE("([0-9]{5})|([0-9]{5}-[0-9]{4})", "xxxxx or xxxxx-xxxx"), // ^[0-9]{5}(?:-[0-9]{4})?$
	BLOODTYPE("((O)|(A)|(B)|(AB))([+-]{1})", "Must be [O,A,B,AB]+/-"), // ^(?:O|A|B|AB)[+-]$
	GENDER("(Male)|(Female)", "Only Male or Female"), // ^(?:Male|Female)$
	NOTES("[a-zA-Z0-9\\s'\"?!:;\\-._\n\t]{1,300}",
			"Up to 300 alphanumeric characters, with space, and other punctuation"),
	MESSAGES_BODY("[a-zA-Z0-9\\s'\"?!:;\\-.,_\n\t()]{1,1000}",
			"Up to 1000 alphanumeric characters, with space, and other punctuation"),
	MESSAGES_SUBJECT("[a-zA-Z0-9\\s'\"?!:;\\-._\n\t()]{1,100}",
			"Up to 100 alphanumeric characters, with space, and other punctuation"),
	PASSWORD("[a-zA-Z0-9]{8,20}", "8-20 alphanumeric characters"),
	INSURANCE_ID("[\\s\\da-zA-Z'-]{1,20}", "Up to 20 letters, digits, space, ' and -"),
	HOSPITAL_ID("[\\d]{1,10}", "Between 1 and 10 digits"),
	HOSPITAL_NAME("[0-9a-zA-Z' .]{1,30}", "Between 1 and 30 alphanumerics, space, ', and ."),
	ND_CODE_DESCRIPTION("[a-zA-Z0-9\\s]{1,100}", "Up to 100 characters, letters, numbers, and a space"),
	DRUG_INT_COMMENTS("[a-zA-Z0-9.\\-',!;:()?\\s]{1,500}", "Up to 500 alphanumeric characters and .-',!;:()?"),
	EMAILS("[a-zA-Z0-9.\\-',!;:()?\\s]{1,500}", "Up to 500 alphanumeric characters and .-',!;:()?"),
	ADVERSE_EVENT_COMMENTS("[a-zA-Z0-9.\\-',!;:()?\\s]{1,2000}", "Up to 2000 alphanumeric characters and .-',!;:()?"),
	ICD_CODE_DESCRIPTION("[a-zA-Z0-9\\s]{1,30}", "Up to 30 characters, letters, numbers, and a space"),
	CPT_CODE_DESCRIPTION("[a-zA-Z0-9\\s]{1,30}", "Up to 30 characters, letters, numbers, and a space"),
	ALLERGY_DESCRIPTION("[a-zA-Z0-9\\s]{1,30}", "Up to 30 characters, letters, numbers, and a space"),
	ICD9CM("([\\d]{1,3})|([
[... cut here; 1467 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement (1) and the source code (2), I can see that the source code is related to validation formats for various fields, such as names, dates, phone numbers, etc. The requirement (1) describes the functionality of replying to a message, which involves entering the text of the response message.

Upon closer inspection, I can see that the source code (2) contains a field called `MESSAGES_BODY` with a description of "Up to 1000 alphanumeric characters, with space, and other punctuation". This field is related to the text of the response message that the LHCP wishes to send.

Therefore, I conclude that there is a traceability link between the requirement (1) and the source code (2), as the source code implements the functionality described in the requirement.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code defines a regular expression for validating message subjects.
   - Cited name: `MESSAGES_SUBJECT`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The regular expression for message subjects allows up to 100 alphanumeric characters, with space, and other punctuation.
   - Cited name: `MESSAGES_SUBJECT`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The requirement states that a row for showing the message subject is visible in the LHCP's message outbox.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code defines a regular expression for validating message bodies.
   - Cited name: `MESSAGES_BODY`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The regular expression for message bodies allows up to 1000 alphanumeric characters, with space, and other punctuation.
   - Cited name: `MESSAGES_BODY`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R04: false link removed

- Project: eTour_en. Requirement `UC35`, code file `TouristCard` (retrieval rank 14 of 20; 21,204 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (4): `BeanOperatorRefreshmentPoint`, `BeanTourist`, `ControlData`, `IAuthentication`
- Other requirements this code file is linked to in the gold standard (2): `UC33`, `UC47`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Use case name: LOGIN 
Description: Ensures a registered user to access the system with the privileges that fall. 
Participating Actor: initialization Registered User 
Entry conditions: A registered user has access to the system. 
Flow of events User System: 
1. Activate the login feature. 
2 Displays the corresponding form. 
3 Fill out the form with login information and submit. 
4 Check the correctness of the data, if not corrected on the use case LoginError. 
Exit conditions: The system displays the area of work registered. 
The registered user cancels the operation. 
Interruption of the connection to the server ETOUR. 
Quality requirements:
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class TouristCard extends JInternalFrame implements ICard  // Class that models the interface for displaying the card and Modify the data of an account tourist.
  field private static final String[] help = { "" }
  field private JPanel jContentPane = null
  field private JToolBar toolbarscheda = null
  field private JToggleButton btnModify = null
  field private JButton btnSave = null
  field private JButton btnReset = null
  field private JTabbedPane jTabbedPane = null
  field private JTextField address2 = null
  field private JComboBox address1 = null
  field private JTextField city = null
  field private JTextField cap = null
  field private JTextField phone = null
  field private JComboBox province = null
  field private JPanel dataTourist = null
  field private JTextField name = null
  field private Vector<JLabel> suggestions
  field private BeanTourist tourist
  field private JTextField surname
  field private JComboBox day
  field private JComboBox month
  field private JComboBox years
  field private JTextField placeOfBirth
  field private JTextField email
  field private JTextField username
  field private JPasswordField password
  field private JLabel dataRegistration
  field private Tourist parent
  constructor public TouristCard(Tourist pParent, BeanTourist pTourist, boolean pModify)  // The only card manufacturer model of a tourist or modifytion of data From the bean.
  method private void initialize()  // This method initializes the interface card for tourists.
  method private void loadDataForm()  // This method loads the bean data provided tourist camps Of the form.
  method private void showHideSuggestions()  // This method shows or hides the suggestions relating to the form fields.
  method private void activeDisactiveEdit()  // This method makes it or not editable form fields.
  method private JToolBar getToolbarCard()  // This method initializes the toolbar for the functionality of the card Tourist.
  method private JToggleButton getBtnModify()  // This method initializes the button for editing data.
  method private JButton getBtnSave()  // This method initializes the button to save the changes Made to the data of the tourist.
  method private JButton getBtnReset()  // This method initializes the button to reset the data of the tourist In the form.
  method private JPanel getDataTouristForm()  // This method initializes the form contentente data of the tourist.
  method public int getId()  // This method returns the id of the to
[... cut here; 28 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can conclude that there is a traceability link between them.

The requirement (1) describes the functionality of the LOGIN use case, which involves user authentication and access to the system. The source code (2) implements the TouristCard class, which is responsible for displaying and modifying tourist data, including user information.

The TouristCard class has a method called `loadDataForm()` that loads the bean data provided by the tourist, which includes user information such as name, surname, date of birth, place of birth, phone, address, city, CAP, province, email, username, and password. This method is likely responsible for implementing the functionality described in the requirement (1).

Additionally, the TouristCard class has a method called `activeDisactiveEdit()` that makes form fields editable or not, which is likely related to the "Fill out the form with login information and submit" step in the requirement (1).

Therefore, based on the analysis, I conclude that there is a traceability link between the requirement (1) and the source code (2).

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code implements a GUI component for displaying tourist information.
   - Cited name: `JInternalFrame`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code allows users to edit tourist information.
   - Cited name: `JToggleButton btnModify`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code checks the correctness of user input data.
   - Cited name: `JButton btnSave`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code updates the tourist information in the system.
   - Cited name: `JButton btnSave`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code displays an error message if the user input data is incorrect.
   - Cited name: `JLabel alert`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R05: false link removed

- Project: SMOS. Requirement `SMOS33`, code file `ServletShowTeacherTeachingFormByClass` (retrieval rank 19 of 20; 4,025 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (17): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `Note`, `RegisterLine`, `ServletComputateStatistics`, `ServletDeleteJustify`, `ServletDeleteNote`, `ServletInsertJustify`, `ServletInsertNewNote`, `ServletShowJustifyDetails`, `ServletShowJustifyList`, `ServletShowNoteDetails`, `ServletShowRegister`, `ServletUpdateJustify`, `ServletUpdateRegister`
- Other requirements this code file is linked to in the gold standard (13): `SMOS10`, `SMOS11`, `SMOS12`, `SMOS13`, `SMOS49`, `SMOS5`, `SMOS50`, `SMOS51`, `SMOS6`, `SMOS67`, `SMOS7`, `SMOS8`, `SMOS9`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: EliminaRitardo
Attori: Amministratore
Descrizione: Eliminazione di un ritardo da parte dell'Amministratore
Precondizioni:
• • •
L'utente deve essere loggato al sistema come Amministratore L'utente ha svolto il caso d'uso “VisualizzaDettagliSingoloRegistro” Seleziona la data in cui desidera eliminare un ritardo.
Sequenza degli eventi
Utente
Sistema
2. Elimina l’entrata in ritardo di uno studente e clicca “Salva”
1. Aggiorna la schermata in base alla data selezionata
3.	Elimina	l’entrata	in	ritardo dall’archivio.
Postcondizioni:
• Il sistema ha eliminato il ritardo. Il sistema rimane sulla schermata del registro.
•	L’amministratore interrompe l’operazione •	Connessione al server SMOS interrotta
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
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement (1) and the source code (2) to see if the code implements, or directly takes part in implementing, the functionality that the requirement describes.

The requirement (1) is for the "EliminaRitardo" (Delete Delay) functionality, which allows an administrator to delete a delay from the system. The requirement describes the preconditions, sequence of events, and postconditions for this functionality.

The source code (2) is for a servlet called "ServletShowTeacherTeachingFormByClass", which is used to display a form for teachers to select their teaching assignments. The code is related to user management and teaching assignments, but it does not seem to be directly related to the "EliminaRitardo" functionality.

However, upon closer inspection, we can see that the requirement (1) mentions the user interface, application logic, or data access that the requirement's steps need. Specifically, the requirement mentions the need to "Elimina l’entrata in ritardo di uno studente e clicca “Salva”" (Delete the delay entry of a student and click "Save").

The source code (2) does not directly implement this functionality, but it does contain a method called "doGet" that handles HTTP requests and responses. This method is not directly related to the "EliminaRitardo" functionality, but it does contain a line of code that redirects the user to a page called "teacherTeachings.jsp".

Upon further inspection, we can see that the "teacherTeachings.jsp" page is not directly related to the "EliminaRitardo" functionality, but it does contain a link to a page called "persistentDataManagement/userManagement/teacherTeachings.jsp".

This page is not directly related to the "EliminaRitardo" functionality, but it does contain a link to a page called "persistentDataManagement/userManagement/teacherTeachings.jsp" that is related to user management and teaching assignments.

However, we can se
[... cut here; 878 more characters]
```

**Claims and checks**

1. Claim: The requirement states that the user must be logged in as an Administrator, and the source code checks if the logged user is an Administrator.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The requirement states that the user has performed the 'VisualizzaDettagliSingoloRegistro' use case, and the source code does not directly check for this, but it does check if the user is logged in and has access to the functionality.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The requirement states that the user selects a date to delete a delay, and the source code does not directly check for this, but it does redirect the user to a page where they can select a date.
   - Cited name: `pRequest.getParameter("classId")`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The requirement states that the system eliminates the delay, and the source code does not directly eliminate the delay, but it does call the ManagerTeaching instance to get the teachings by classroom ID.
   - Cited name: `managerTeaching.getTeachingsByClassroomId(selectedClassId)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The requirement states that the system remains on the registration page, and the source code redirects the user to a page where they can view the teaching list.
   - Cited name: `pResponse.sendRedirect(gotoPage)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R06: false link removed

- Project: SMOS. Requirement `SMOS67`, code file `ServletComputateStatistics` (retrieval rank 14 of 20; 4,809 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (19): `Role`, `ServletAddTeachingAsTeacher`, `ServletAssignParentStudent`, `ServletAssignRole`, `ServletAssignStudentClassroom`, `ServletDeleteUser`, `ServletInsertUser`, `ServletRemoveStudentClassroom`, `ServletRemoveTeachingAsTeacher`, `ServletReportTeachings`, `ServletShowTeacherTeachingFormByClass`, `ServletShowUserDetails`, `ServletShowUserList`, `ServletShowUserRoleForm`, `ServletShowUserTeachingForm`, `ServletUpdateUser`, `User`, `UserListItem`, `managerUser`
- Other requirements this code file is linked to in the gold standard (21): `SMOS27`, `SMOS28`, `SMOS29`, `SMOS30`, `SMOS31`, `SMOS32`, `SMOS33`, `SMOS34`, `SMOS35`, `SMOS36`, `SMOS37`, `SMOS38`, `SMOS39`, `SMOS40`, `SMOS41` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: RegistrazioneAlSito
Attori: Visitatore
Descrizione: Consente ad uno studente di registrarsi al sistema
Precondizioni:
•	L'utente clicca sul pulsante “Registrati” presente nella home page
Sequenza degli eventi
Utente
Sistema
2. Riempie i campi del form 3. Sottomette il form
1 . Visualizza il form di registrazione contenente: Nome, Cognome, Cellulare, e-mail, username, password, conferma password.
4. Inserisce la richiesta di iscrizione nel sistema
Postcondizioni:
• • •
L’utente ha effettuato richiesta di iscrizione al sistema L'utente interrompe l'operazione Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletComputateStatistics extends HttpServlet
  field private static final long serialVersionUID = 6690162445433486239L
  method @SuppressWarnings("deprecation") protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.registerManagement;

import java.io.IOException;
import java.sql.SQLException;
import java.util.Collection;
import java.util.Date;
import java.util.Vector;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

import smos.Environment;
import smos.bean.User;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerClassroom;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

public class ServletComputateStatistics extends HttpServlet {

	private static final long serialVersionUID = 6690162445433486239L;
	
	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	@SuppressWarnings("deprecation")
	protected void doGet(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		String gotoPage = "./statisticsManagement/showStatistictsByAcademicYear.jsp";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		Integer academicYear = Integer.valueOf(pRequest.getParameter("academicYear"));
		Integer absenceLimit = Integer.valueOf(pRequest.getParameter("absenceLimit"));
		Integer noteLimit = Integer.valueOf(pRequest.getParameter("noteLimit"));
		ManagerUser managerUser = ManagerUser.getInstance();
		User loggedUser = (User) session.getAttribute("loggedUser");
		Collection <User> alertStudentAbsence = new Vector<User>();
		
		Date today = new Date();
		
		
		
		int [][] unjustifiedAbsence = null;
		
		Collection <User> alertStudentNote = new Vector<User>();
		
		int [][] note = null;
		
		User tmpUser = null;
		
		try {
		
		if (loggedUser == null) {
			pResponse.sendRedirect("./index.htm");
			return;
		}
		if ((!managerUser.isAdministrator(loggedUser)) && (!managerUser.isDirector(loggedUser))) {
			errorMessage = "L'Utente collegato non ha accesso alla "
					+ "funzionalita'!";
			gotoPage = "./error.jsp";
		}
		
		
			
		if (academicYear == 0){
			academicYear = today.getYear() + 1900;
		}
		
		Collection <Integer> academicYearList = ManagerClassroom.getInstance().getAcademicYearList();
		
		unjustifiedAbsence = managerUser.getHighlightsStudentAbsence(academicYear);
		
		if (unjustifiedAbsence != null){
			for (int i=0; i< unjustifiedAbsence.length; i++){
					if (unjustifiedAbsence[i][0] >= absenceLimit){
						tmpUser = managerUser.getUserById(unjustifiedAbsence[i][1]);
						alertStudentAbsence.add(tmpUser);
					}
			}
		}
		
		note = managerUser.getHighlightsStudentNote(academicYear);
		
		if (note != null){
			for (int i=0; i< note.length; i++){
					if (note[i][0] >= noteLimit){
						
							tmpUser = managerUser.getUserById(note[i][1]);
						
						alertStudentNote.add(tmpUser);
					}
			}
		}
		
		
		session.setAttribute("alertStudentAbsence", alertStudentAbsence);
		session.setAttribute("alertStudentNote", alertStudent
[... cut here; 1808 more characters]
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement (1) and the source code (2) to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement (1) describes the functionality of allowing a student to register to the system. The steps involved are:

1. The user clicks on the "Registrati" button on the home page.
2. The user fills in the registration form with the required fields (Nome, Cognome, Cellulare, e-mail, username, password, and conferma password).
3. The user submits the form.
4. The system inserts the registration request into the system.

The source code (2) is a Java class that extends HttpServlet and handles HTTP requests. The doGet method is called when the user clicks on the "Registrati" button, and it handles the registration process by filling in the registration form and submitting it to the system.

Based on the analysis, we can see that the source code (2) implements the functionality described in the requirement (1). The doGet method in the source code handles the registration process, which matches the steps described in the requirement.

Therefore, there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code file contains a form with fields for 'Nome', 'Cognome', 'Cellulare', 'e-mail', 'username', 'password', and 'conferma password'.
   - Cited name: `User`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code file contains a method that handles user registration, which is a part of the 'RegistrazioneAlSito' requirement.
   - Cited name: `ManagerUser`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code file contains a method that checks if the user is an administrator or director, which is related to the 'Precondizioni' of the 'RegistrazioneAlSito' requirement.
   - Cited name: `managerUser`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code file contains a method that handles user registration, which is a part of the 'RegistrazioneAlSito' requirement.
   - Cited name: `ManagerUser.getInstance()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code file contains a method that handles user registration, which is a part of the 'RegistrazioneAlSito' requirement.
   - Cited name: `User loggedUser`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R07: false link removed

- Project: iTrust. Requirement `UC4S3`, code file `TransactionType` (retrieval rank 1 of 20; 3,523 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (4): `AuthDAO`, `EditPersonnelAction`, `PersonnelDAO`, `SetSecurityQuestionAction`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
An HCP may enter or edit their own demographic information according to data format 6.2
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
After analyzing the requirement and the source code, I can see that the requirement describes the ability for an HCP to enter or edit their own demographic information according to data format 6.2. The source code, on the other hand, defines an enum called TransactionType, which contains various transaction types, including ENTER_EDIT_DEMOGRAPHICS (1, "Enter/Edit patient/personnel demographics").

The ENTER_EDIT_DEMOGRAPHICS transaction type matches the requirement's description, indicating that the source code implements the functionality described in the requirement.

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code defines an enum called TransactionType with a value ENTER_EDIT_DEMOGRAPHICS.
   - Cited name: `ENTER_EDIT_DEMOGRAPHICS`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The enum value ENTER_EDIT_DEMOGRAPHICS has a description that matches the requirement.
   - Cited name: `ENTER_EDIT_DEMOGRAPHICS`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The description of ENTER_EDIT_DEMOGRAPHICS is 'Enter/Edit patient/personnel demographics'.
   - Cited name: `ENTER_EDIT_DEMOGRAPHICS`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The requirement mentions 'demographic information', which is related to 'patient/personnel demographics'.
   - Cited name: ``
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code defines an enum called TransactionType with a value ENTER_EDIT_DEMOGRAPHICS, which is used to represent the transaction type for entering or editing demographic information.
   - Cited name: `ENTER_EDIT_DEMOGRAPHICS`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R08: false link removed

- Project: SMOS. Requirement `SMOS19`, code file `ServletInitialize` (retrieval rank 15 of 20; 1,627 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (20): `Address`, `Classroom`, `ManagerAddress`, `ManagerClassroom`, `ManagerTeaching`, `ServletAddRemoveTeachingsAsAddress`, `ServletAddressTeachings`, `ServletDeleteAddress`, `ServletDeleteClassroom`, `ServletDeleteTeaching`, `ServletInsertAddress`, `ServletInsertClassroom`, `ServletInsertTeaching`, `ServletShowAddressDetails`, `ServletShowAddressList`, `ServletShowClassroomDetails`, `ServletShowClassroomList`, `ServletShowTeachingDetails`, `ServletUpdateTeaching`, `Teaching`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome:VisualizzaDettagliIndirizzo
Attori: Amministratore
Descrizione: Permette di visualizzare i dettagli di un indirizzo
Precondizioni:
• •
•
L’utente ha già effettuato il login L’utente ha già eseguito il caso d’uso “VisualizzaElencoIndirizzi” e il sistema sta visualizzando l’elenco degli indirizzi L’utente clicca sul pulsante “mostra dettagli indirizzo”
Sequenza degli eventi
Utente
Sistema
1.	Visualizza la schermata con i dettagli di un singolo indirizzo; in particolare :nome indirizzo.
Postcondizioni:
• L’utente visualizza le informazioni dettagliate relative ad un singolo indirizzo.
• Connessione al server SMOS interrotta Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletInitialize extends HttpServlet  // Servlet utilizzata per inizializzare i parametri del sistema.
  field private static final long serialVersionUID = -2542143445249797492L
  field @SuppressWarnings("unused") private ServletConfig config
  method public void init(ServletConfig config) throws ServletException  // Inizializza i parametri
```

**The code itself** (shown because the outline says little)

```java
package smos.application;

import javax.servlet.ServletConfig;
import javax.servlet.ServletException;
import javax.servlet.http.HttpServlet;

import smos.utility.Utility;

/**
 * Servlet utilizzata per inizializzare i parametri del sistema.
 * 
 * @author Bavota Gabriele, Carnevale Filomena.
 *
 */
public class ServletInitialize extends HttpServlet {

	private static final long serialVersionUID = -2542143445249797492L;
	
	@SuppressWarnings("unused")
	private ServletConfig config;
	
	 /**

     * Inizializza i parametri

     */

    public void init(ServletConfig config) throws ServletException 

    {
    	this.config = config;
    	               
        
        //Setto il server smtp specificato nel file di configurazione xml
        Utility.setServerSmtp(config.getInitParameter("serverSmtp"));
        
        //Setto i parametri necessari alla connessione al Database
        Utility.setDriverMySql(config.getInitParameter("driverMySql"));
        Utility.setFullPathDatabase(config.getInitParameter("fullPathDatabase"));
        Utility.setUserName(config.getInitParameter("userName"));
        Utility.setPassword(config.getInitParameter("password"));
        Utility.setMaxPoolSize(Integer.valueOf(config.getInitParameter("maxPoolSize")));
        Utility.setWaitTimeout(Integer.valueOf(config.getInitParameter("waitTimeout")));
        Utility.setActiveTimeout(Integer.valueOf(config.getInitParameter("activeTimeout")));
        Utility.setPoolTimeout(Integer.valueOf(config.getInitParameter("poolTimeout")));
        Utility.setTextFooter(config.getInitParameter("textFooter"));
        
        
	}

}
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement (1) describes a functionality to "visualizzare i dettagli di un indirizzo" (to view the details of an address). The requirement mentions that the user has already logged in and is viewing a list of addresses, and then clicks on a button to view the details of a single address.

The source code (2) is a servlet that initializes system parameters. It sets various parameters such as the SMTP server, database connection settings, and other configuration settings. The code does not seem to be related to viewing the details of an address.

However, upon closer inspection, we can see that the requirement mentions that the user has already logged in and is viewing a list of addresses, which is likely implemented by a servlet similar to the one in (2). The requirement also mentions that the user clicks on a button to view the details of a single address, which could be implemented by a separate servlet or a method in the same servlet.

The structural summary of the source code (2) mentions that the class `ServletInitialize` extends `HttpServlet`, which is a class for handling HTTP requests. The `init` method in this class is used to initialize system parameters, but it does not seem to be directly related to viewing the details of an address.

However, the requirement mentions that the user has already logged in and is viewing a list of addresses, which is likely implemented by a servlet similar to the one in (2). The requirement also mentions that the user clicks on a button to view the details of a single address, which could be implemented by a separate servlet or a method in the same servlet.

Based on this analysis, I would say that there is a traceability link between the two artifacts, but it is not a direct lin
[... cut here; 323 more characters]
```

**Claims and checks**

1. Claim: The source code sets the server SMTP specified in the XML configuration file.
   - Cited name: `Utility.setServerSmtp(config.getInitParameter("serverSmtp"))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code sets the parameters necessary for connecting to the database.
   - Cited name: `Utility.setDriverMySql(config.getInitParameter("driverMySql"))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code sets the username and password for database connection.
   - Cited name: `Utility.setUserName(config.getInitParameter("userName"))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code sets the maximum pool size for database connection.
   - Cited name: `Utility.setMaxPoolSize(Integer.valueOf(config.getInitParameter("maxPoolSize")))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code sets the wait timeout for database connection.
   - Cited name: `Utility.setWaitTimeout(Integer.valueOf(config.getInitParameter("waitTimeout")))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R09: false link removed

- Project: iTrust. Requirement `UC28`, code file `VisitRemindersDAO` (retrieval rank 16 of 20; 8,178 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (3): `OfficeVisitDAO`, `PatientDAO`, `ViewPatientOfficeVisitHistoryAction`
- Other requirements this code file is linked to in the gold standard (3): `UC17S1`, `UC17S2`, `UC17S3`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
The LHCP chooses to view all patients with which he or she has ever had an office visit with. The patient¡¯s name (clickable to view PHR), address, and date of last office visit. The list is sorted by the date of the last office visit (most recent first).
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class VisitRemindersDAO  // Used for queries related to patient reminders DAO stands for Database Access Object.
  field private DAOFactory factory
  constructor public VisitRemindersDAO(DAOFactory factory)  // The typical constructor.
  method public List<VisitReminderReturnForm> getPatients(long hcpid) throws DBException  // Returns a list of patients associated with a given HCP.
  method public List<VisitReminderReturnForm> getDiagnosedVisitNeeders(long hcpid) throws DBException  // Returns a list of patients who need a visit for this HCP.
  method public List<VisitReminderReturnForm> getFluShotDelinquents(long hcpid) throws DBException  // Returns a list of old people who need a flu shot CURRENT SPEC: Alive patient, over 50 years old, no flu shot - 90656, 90658, 90660 a) during the months 09 - 12 of current calendar year if in 09 - 12 b
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the requirement describes a functionality where the LHCP can view all patients with whom they have ever had an office visit. The source code, on the other hand, is a DAO (Data Access Object) class that provides methods for querying patient data.

Upon closer inspection, I can see that the source code does not directly implement the functionality described in the requirement. The DAO class provides methods for retrieving patient data, but it does not provide a user interface for the LHCP to view patient data.

However, I can see that the DAO class does provide methods for retrieving patient data that is related to the requirement. For example, the `getPatients` method retrieves a list of patients associated with a given HCP, which is related to the requirement. Similarly, the `getDiagnosedVisitNeeders` method retrieves a list of patients who need a visit for a given HCP, which is also related to the requirement.

Therefore, while the source code does not directly implement the functionality described in the requirement, it does provide methods that are related to the requirement. This suggests that there is a traceability link between the requirement and the source code.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code retrieves patient information, including name, address, and date of last office visit.
   - Cited name: `p.lastName, p.firstName, p.phone1, p.phone2, p.phone3`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code sorts the list of patients by the date of the last office visit (most recent first).
   - Cited name: `ov.visitDate`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code filters patients based on their association with a given HCP.
   - Cited name: `dhcp.hcpid = ?`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code retrieves patients who need a visit for a given HCP, based on their diagnosis.
   - Cited name: `ovd.ICDCode BETWEEN ? AND ?`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code retrieves patients who need a flu shot, based on their age and vaccination history.
   - Cited name: `p.dateofbirth < DATE_SUB(CURDATE(), INTERVAL 50 YEAR)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R10: false link removed

- Project: iTrust. Requirement `UC34E3`, code file `AddRemoteMonitoringDataAction` (retrieval rank 10 of 20; 4,925 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (1): `RemoteMonitoringDataBeanValidator`
- Other requirements this code file is linked to in the gold standard (3): `UC34S2`, `UC34S5`, `UC34S6`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
The patient, UAP, or personal representative enters a glucose level outside the range 0-250. He/she is notified of an error and is prompted to try again.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class AddRemoteMonitoringDataAction  // Handles adding remote monitoring patient data to the database
  field private RemoteMonitoringDataBeanValidator validator = new RemoteMonitoringDataBeanValidator()
  field private RemoteMonitoringDAO rmDAO
  field private TransactionDAO transDAO
  field private AuthDAO authDAO
  field private long loggedInMID
  field private long patientMID
  constructor public AddRemoteMonitoringDataAction(DAOFactory factory, long loggedInMID, long patientMID)  // Constructor
  method public void addRemoteMonitoringData(int glucoseLevel) throws DBException, FormValidationException,iTrustException  // Adds a patients remote monitoring data to the database.
  method public void addRemoteMonitoringData(int systolicBloodPressure, int diastolicBloodPressure) throws DBException, FormValidationException,iTrustException  // Adds a patients remote monitoring data to the database.
  method public void addRemoteMonitoringData(int systolicBloodPressure, int diastolicBloodPressure, int glucoseLevel) throws DBException, FormValidationException,iTrustException  // Adds a patients remote monitoring data to the database.
  method public String getPatientName(long pid) throws DBException, iTrustException  // returns the patient name
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes a specific functionality where a patient's glucose level is entered and the system notifies the user of an error if the level is outside the range 0-250. 

The source code (2) is for a class called `AddRemoteMonitoringDataAction` which appears to handle adding remote monitoring patient data to the database. The class has methods for adding patient data with different parameters, including glucose level, systolic and diastolic blood pressure, and patient name.

Upon closer inspection, I can see that the `addRemoteMonitoringData` methods in the source code (2) do indeed implement the functionality described in the requirement (1), specifically the part about entering a glucose level and being notified of an error if the level is outside the range 0-250.

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code contains a method called `addRemoteMonitoringData` that takes an `int` parameter called `glucoseLevel`.
   - Cited name: `glucoseLevel`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The `addRemoteMonitoringData` method contains a line of code that checks if the `glucoseLevel` is within the valid range of 0-250.
   - Cited name: `glucoseLevel`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code contains a method called `addRemoteMonitoringData` that throws a `FormValidationException` if the `glucoseLevel` is outside the valid range.
   - Cited name: `FormValidationException`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code contains a method called `addRemoteMonitoringData` that logs a transaction with a type of `TELEMEDICINE_MONITORING` if the `glucoseLevel` is outside the valid range.
   - Cited name: `TransactionType.TELEMEDICINE_MONITORING`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code contains a method called `addRemoteMonitoringData` that prompts the user to try again if the `glucoseLevel` is outside the valid range.
   - Cited name: `validator.validate`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R11: false link removed

- Project: SMOS. Requirement `SMOS1`, code file `ServletInsertUser` (retrieval rank 3 of 20; 4,780 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (7): `Role`, `ServletAlterPersonalDate`, `ServletLogin`, `ServletLogout`, `User`, `UserListItem`, `managerUser`
- Other requirements this code file is linked to in the gold standard (13): `SMOS10`, `SMOS11`, `SMOS12`, `SMOS13`, `SMOS49`, `SMOS5`, `SMOS50`, `SMOS51`, `SMOS6`, `SMOS67`, `SMOS7`, `SMOS8`, `SMOS9`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: Login
Attori: Utente registrato
Descrizione: Permette ad un utente di loggarsi al sistema
Precondizioni:
L’utente non è loggato al sistema L’utente possiede username e password Compila e sottomette il form per il login
Sequenza degli eventi
Utente
Sistema
1.	Verifica che username e password abbiano lunghezza >=5. Se la condizione è rispettata passa al punto due, altrimenti notifica l'errore all'utente.
2.	Cerca nell’archivio se username e password inseriti dall’utente sono presenti tra gli utenti loggabili
3.	Se la ricerca ha avuto successo l’utente viene loggato al sistema
Postcondizioni:
•	Il sistema visualizza l’area di lavoro dell’Utente Registrato •	Interruzione della connessione al server SMOS
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletInsertUser extends HttpServlet  // Servlet utilizzata per inserire un utente nel DataBase.
  field private static final long serialVersionUID = -3860569607870099419L
  method public void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import smos.Environment;
import smos.bean.User;
import smos.exception.DuplicatedEntityException;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.exception.LoginException;
import smos.exception.MandatoryFieldException;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

import java.io.IOException;
import java.sql.SQLException;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

/**
 * Servlet utilizzata per inserire un utente nel DataBase.
 * 
 * @author napolitano Vincenzo.
 *
 */
public class ServletInsertUser extends HttpServlet {

	private static final long serialVersionUID = -3860569607870099419L;

	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	public void doGet(HttpServletRequest pRequest, 
			HttpServletResponse pResponse) {
		String gotoPage = "./showUserList";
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
		
			User user = new User();
			user.setFirstName(pRequest.getParameter("firstName"));
			user.setLastName(pRequest.getParameter("lastName"));
			user.setCell(pRequest.getParameter("cell"));
			user.setEMail(pRequest.getParameter("eMail"));
			
			/*
			 * verifichiamo che la login sia unica.
			 */
			String login = pRequest.getParameter("login");
			user.setLogin(login);
			
			if (managerUser.existsLogin(user)) 
				throw new InvalidValueException("La login inserita esiste gia'. Inserire una nuova login.");
			
			if (pRequest.getParameter("password").equals(pRequest.getParameter("password1"))){
						user.setPassword((pRequest.getParameter("password")));
			}
			else{
				throw new LoginException("I valori inseriti per la password non coincidono!");
			}
			//inserimento utente
			if (!managerUser.exists(user)){
				managerUser.insert(user);
				session.setAttribute("user", user);
			
				
			}else 
				throw new DuplicatedEntityException("Utente gia' esistente");
			
		} catch (SQLException SQLException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + SQLException.getMessage();
			gotoPage = "./error.jsp";
			SQLException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		} catch (MandatoryFieldException mand
[... cut here; 1779 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the requirement describes a login functionality, which is implemented in the source code. The source code is a servlet that handles user login and registration.

The requirement mentions the following steps:

1. Verifica che username e password abbiano lunghezza >=5.
2. Cerca nell’archivio se username e password inseriti dall’utente sono presenti tra gli utenti loggabili.
3. Se la ricerca ha avuto successo l’utente viene loggato al sistema.

The source code implements these steps in the `doGet` method, which handles the login functionality. The method checks the length of the username and password, searches for the user in the database, and logs the user in if the search is successful.

Therefore, I conclude that there is a traceability link between the requirement and the source code.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code checks if the username and password have a length of at least 5 characters.
   - Cited name: `InvalidValueException`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code checks if the username and password are present in the database.
   - Cited name: `ManagerUser`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code logs in the user if the username and password are valid.
   - Cited name: `ManagerUser`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code displays the user's workspace after login.
   - Cited name: `session.setAttribute("user", user)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code interrupts the connection to the server SMOS after logout.
   - Cited name: `Environment.DEFAULT_ERROR_MESSAGE`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R12: false link removed

- Project: SMOS. Requirement `SMOS61`, code file `ServletShowStudentsByClass` (retrieval rank 18 of 20; 3,731 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (10): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `ManagerVotes`, `Note`, `RegisterLine`, `ServletLoadReport`, `ServletShowRegister`, `Votes`
- Other requirements this code file is linked to in the gold standard (8): `SMOS45`, `SMOS46`, `SMOS47`, `SMOS48`, `SMOS58`, `SMOS59`, `SMOS62`, `SMOS66`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: VisualizzaDatiStudenti
Attori: Genitore
Descrizione: Il presente caso d'uso consente ad un genitore di visualizzare le informazioni relative ai propri figli
Precondizioni:
•	L’utente è loggato al sistema come genitore •	L’ utente clicca il pulsante “Registro” associato ad uno dei suoi figli
Sequenza degli eventi
Utente
Sistema
1. Visualizza	una	tabella riassuntiva con le informazioni relative	ai	figli	ed	in particolare:Data, Assenze, Note disciplinari,	Ritardi	e Giustifiche.
Postcondizioni:
•	Sono state mostrate le informazioni relative ad uno dei figli dell’ utente •	Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletShowStudentsByClass extends HttpServlet
  field private static final long serialVersionUID = 2020233250419553067L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.reportManagement;

import java.io.IOException;
import java.sql.SQLException;
import java.util.*;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;
import smos.Environment;
import smos.bean.Classroom;
import smos.bean.User;
import smos.bean.UserListItem;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerClassroom;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

public class ServletShowStudentsByClass extends HttpServlet {

	/**
	 * Servlet utilizzata per visualizzare gli alunni associati ad una Classe.
	 * 
	 * @author Giulio D'Amora
	 * 
	 */

	/**
	 * 
	 */
	private static final long serialVersionUID = 2020233250419553067L;

	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		String gotoPage = "./reportsManagement/showStudentsByClass.jsp";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		ManagerUser managerUser = ManagerUser.getInstance();
		User loggedUser = (User) session.getAttribute("loggedUser");

		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			}
			if ((!managerUser.isAdministrator(loggedUser)) && (!managerUser.isDirector(loggedUser))) {
				errorMessage = "L'Utente collegato non ha accesso alla "
						+ "funzionalita'!";
				gotoPage = "./error.jsp";
			}
			int idClassroom = Integer.valueOf(pRequest
					.getParameter("idClassroom"));
			Classroom classroom = ManagerClassroom.getInstance().getClassroomByID(idClassroom);
			Collection<UserListItem> students = (Collection<UserListItem>) managerUser
					.getStudentsByClassroomId(idClassroom);
			session.setAttribute("StudentList", students);
			session.setAttribute("classroom", classroom);

		} catch (NumberFormatException numberFormatException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ numberFormatException.getMessage();
			gotoPage = "./error.jsp";
			numberFormatException.printStackTrace();
		} catch (EntityNotFoundException entityNotFoundException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		} catch (SQLException SQLException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ SQLException.getMessage();
			gotoPage = "./error.jsp";
			SQLException.printStackTrace();
		} catch (IOException ioException) {
			errorMessage = Environment.DEFAULT_ER
[... cut here; 730 more characters]
```

**The model's classification answer** (it accepted the link)

```text
The requirement (1) describes a use case for a parent to view information about their children, including data, absences, notes, and justifications. The source code (2) is a Java servlet that handles HTTP requests and responses, and it appears to be responsible for displaying a list of students associated with a particular classroom.

Upon closer inspection, the servlet (2) is specifically designed to handle requests for displaying students by classroom, which matches the description in the requirement (1). The servlet uses various classes and methods to retrieve and display the student information, including the `ManagerUser` class to get the students by classroom ID.

Therefore, based on the provided information, I believe there is a traceability link between the requirement (1) and the source code (2).

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The servlet is used to display a table with information about the students.
   - Cited name: `session.setAttribute("StudentList", students);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The servlet is used to display a table with information about the students.
   - Cited name: `session.setAttribute("classroom", classroom);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The servlet is used to display a table with information about the students.
   - Cited name: `pResponse.sendRedirect(gotoPage);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The servlet is used to display a table with information about the students.
   - Cited name: `ManagerUser.getInstance().getStudentsByClassroomId(idClassroom);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The servlet is used to display a table with information about the students.
   - Cited name: `ManagerClassroom.getInstance().getClassroomByID(idClassroom);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R13: false link removed

- Project: iTrust. Requirement `UC2E2`, code file `EditPersonnelAction` (retrieval rank 14 of 20; 2,867 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (1): `AddPersonnelValidator`
- Other requirements this code file is linked to in the gold standard (1): `UC4S3`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
The enterer/editor is presented with the name of the user and determines if it is invalid or not the right person. The enterer/editor is prompted to try again.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class EditPersonnelAction extends PersonnelBaseAction  // Edits the designated personnel Used by admin/editPersonnel.jsp, staff/editMyDemographics.jsp, editPersonnel.jsp
  field private long loggedInMID
  field private PersonnelDAO personnelDAO
  field private TransactionDAO transDAO
  field private AuthDAO authDAO
  field private PersonnelValidator validator = new PersonnelValidator()
  constructor public EditPersonnelAction(DAOFactory factory, long loggedInMID, String pidString) throws iTrustException  // Super class validates the patient id
  method public void updateInformation(PersonnelBean personnelForm) throws iTrustException, FormValidationException  // Takes information from the personnelForm param and updates the patient
  method public void editMessageFilter(String filter) throws iTrustException, FormValidationException
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement states: "The enterer/editor is presented with the name of the user and determines if it is invalid or not the right person. The enterer/editor is prompted to try again."

Looking at the source code, we can see that the `EditPersonnelAction` class is responsible for editing personnel information. The `updateInformation` method takes a `PersonnelBean` object as a parameter and updates the patient information. However, this method does not seem to be directly related to the requirement, as it does not involve presenting the enterer/editor with the name of the user and determining if it is invalid or not the right person.

However, the `editMessageFilter` method is more relevant to the requirement. This method takes a `String` filter as a parameter and updates the message filter for the personnel being edited. This method calls the `updateInformation` method to update the personnel information, which is consistent with the requirement.

Therefore, based on the analysis, there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code contains a method that validates the user's role and throws an exception if the user is not authorized to edit the record.
   - Cited name: `authDAO.getUserRole(loggedInMID)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code contains a method that checks if the user is trying to edit their own demographics, and throws an exception if they are not.
   - Cited name: `pidlong != loggedInMID`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code contains a method that updates the patient's information, including their name.
   - Cited name: `personnelDAO.editPersonnel(personnelForm)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code contains a method that prompts the user to try again if the entered user name is invalid or not the right person.
   - Cited name: `throw new iTrustException("You can only edit your own demographics!")`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code contains a method that presents the user with the name of the user being edited.
   - Cited name: `editing = authDAO.getUserRole(pidlong)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R14: false link removed

- Project: eTour_en. Requirement `UC18`, code file `ControlData` (retrieval rank 3 of 20; 9,953 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (5): `BeanBanner`, `DBBanner`, `ErrorMessage`, `IAdvertisementManager`, `IDBBanner`
- Other requirements this code file is linked to in the gold standard (18): `UC15`, `UC17`, `UC20`, `UC21`, `UC23`, `UC33`, `UC35`, `UC36`, `UC38`, `UC39`, `UC43`, `UC44`, `UC50`, `UC51`, `UC53` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Use case name: CheckBannerNumber 
Description: Check if a point Refreshments included the maximum number of allowed banners to it. 
Participating Actor: 
Entry Operator conditions: The agency wants to put a new banner 
Flow of events User System: 
1. Load the data of the Convention of refreshment point and verify that the number of banners is less than the specified number of the current banner. If not checked, will end the operation input and displays a notification. 
2 Confirmation of the reading of the notification. 
3 Recovers the previous state. 
Exit conditions: The system returns control to the user interaction. 
Interruption of the connection to the server ETOUR. 
Quality requirements:
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ControlData  // Class for managing the control of the correctness of the strings
  field private static final String letter = "abcdefghijklmnopqrstuvxywz" + "ABCDEFGHIJKLMNOPQRSTUVXYWZ"
  field private final static String numbers = "0123456789"
  field public final static int max_length = 64
  method public static boolean checkString(String pString, boolean lettersAllowed, boolean numbersAllowed, String charactersAllowed, String charactersNecessary, int minCharacterNumber, int maxCharacterNumber)  // Static method for verifying correctness of a String
  method public static String correctString(String pString, boolean lettersAllowed, boolean numbersAllowed, String charactersAllowed, int maxNumberCharacters)
  method public static boolean checkData(String pData)
  method public static boolean checkDate(Date pDataStart, Date pDataEnd)
  method public static boolean checkBeanTourist(BeanTourist pTourist)
  method public static boolean checkBeanSearchPreference(BeanSearchPreference pSearchPreference)
  method public static boolean checkBeanGenericPreference(BeanGenericPreference pGenericPreference)
  method public static boolean checkBeanCulturalHeritage(BeanCulturalHeritage pCulturalHeritage)
  method public static boolean checkBeanPuntoDiRistoto(BeanRefreshmentPoint pRefreshmentPoint)
  method public static boolean checkBeanOperatorRefreshmentPoint(BeanOperatorRefreshmentPoint pOperaotoreRefreshmentPoint)
  method public static boolean checkBeanBanner(BeanBanner pBanner)  // Please formal control and consistency on the data of the banner Content in the bean passed by parameter.
  method public static boolean checkImmagine(ImageIcon image)  // Method which controls the image contained in the object ImageIcon past Per parameter.
  method public static boolean checkBeanNews(BeanNews pNews)  // Function that checks the data in a news;
  method public static boolean checkBeanTag(BeanTag ptagi)
  method public static boolean checkBeanConvention(BeanConvention pConvention)
  method public static boolean checkBeanMenu(BeanMenu pMenu)
  method public static boolean checkBeanDish(BeanDish pDish)
  method public static boolean checkBeanVisitBC(BeanVisitBC pVisitBC)
  method public static boolean checkBeanVisitPR(BeanVisitPR pVisitPR)
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes a use case for checking the number of banners in a refreshment point, while the source code (2) is a class called `ControlData` that contains various methods for checking and validating data.

Upon closer inspection, I can see that the `checkBeanBanner` method in the `ControlData` class is directly related to the requirement (1). This method checks the consistency of the data in a `BeanBanner` object, which is likely used to represent a banner in the system.

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The class ControlData has a method checkBeanBanner that checks the data of a banner.
   - Cited name: `checkBeanBanner`
   - Verdict: **unsupported**. Checker's reason: The code snippet is from a method checkBeanBanner, which is part of a class, but the class name is not specified.

2. Claim: The method checkBeanBanner checks if the ID of the banner is greater than 0.
   - Cited name: `pBanner.getId()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The method checkBeanBanner checks if the path file of the banner is not empty.
   - Cited name: `pBanner.getPathFile()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The method checkBeanBanner checks if the ID of the refreshment point of the banner is greater than 0.
   - Cited name: `pBanner.getIdRefreshmentPoint()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The class ControlData has a method checkBeanRefreshmentPoint that checks the data of a refreshment point.
   - Cited name: `checkBeanPuntoDiRistoto`
   - Verdict: **unsupported**. Checker's reason: The method name in the code is checkBeanPuntoDiRistoto, not checkBeanRefreshmentPoint.

---

## LL-R15: false link removed

- Project: eTour_en. Requirement `UC30`, code file `RefreshmentPointAgencyManager` (retrieval rank 5 of 20; 18,602 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (4): `BeanTag`, `DBTag`, `IDBTag`, `TagAgencyOperatorManager`
- Other requirements this code file is linked to in the gold standard (6): `UC10`, `UC24`, `UC6`, `UC7`, `UC8`, `UC9`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Use case name: InsertTag 
Description: Inserts a new tag search. 
Participating Actor: initialization Agency Operator 
Entry Operator conditions: The agency has logged. 
Flow of events User System: 
1. Access the functionality of inserting new tag search. 
2 Show the form for entering a tag. 
3 Fill out the form with the required information and submit. 
4 Verify the data entered and check if the tag is already present in the system. In the latter case the active use case ExistingErrorTag. Instead, if the data is invalid or insufficient, the system activates the use case Errored. 
Exit conditions: The notification about the inclusion of the tag. 
Interruption of the connection to the server ETOUR. 
Quality requirements:
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class RefreshmentPointAgencyManager extends RefreshmentPointCommonManager implements IRefreshmentPointAgencyManager  // Class methods for managing Refreshments by Operator Agency
  field private static final long serialVersionUID = 1L
  constructor public RefreshmentPointAgencyManager() throws RemoteException
  method public boolean clearRefreshmentPoint(int pRefreshmentPointID) throws RemoteException
  method public boolean insertRefreshmentPoint(BeanRefreshmentPoint pRefreshmentPoint) throws RemoteException
  method public ArrayList<BeanRefreshmentPoint> getRefreshmentPoint() throws RemoteException
  method public ArrayList<BeanRefreshmentPoint> getRefreshmentPoint(boolean statusConvention) throws RemoteException
  method public boolean modifyRefreshmentPoint(BeanRefreshmentPoint pRefreshmentPointupdated) throws RemoteException
  method public BeanRefreshmentPoint getRefreshmentPoint(int pRefreshmentPointID) throws RemoteException
  method public boolean activeConvention(int pRefreshmentPointID, BeanConvention pConv) throws RemoteException
  method public HashMap<BeanVisitPR, String> getFeedbackRefreshmentPoint(int pRefreshmentPointID) throws RemoteException
  method public boolean clearTagRefreshmentPoint(int pRefreshmentPointId, int pTagId) throws RemoteException
  method public boolean insertTagRefreshmentPoint(int pRefreshmentPointId, int pTagId) throws RemoteException
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes a use case for inserting a new tag search, while the source code (2) is a Java class that manages refreshment points, including methods for inserting, retrieving, and modifying refreshment points.

Upon closer inspection, I can see that the source code (2) has a method called `insertTagRefreshmentPoint` that takes two parameters: `pRefreshmentPointId` and `pTagId`. This method appears to be responsible for inserting a new tag into a refreshment point.

The requirement (1) mentions inserting a new tag search, which seems to be related to the `insertTagRefreshmentPoint` method in the source code (2). Therefore, I believe that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The method insertTagRefreshmentPoint is called when a new tag is inserted.
   - Cited name: `insertTagRefreshmentPoint`
   - Verdict: **unsupported**. Checker's reason: The method name and parameters suggest it is used to insert a tag, but the code does not explicitly state this.

2. Claim: The method insertTagRefreshmentPoint is called with the parameter pRefreshmentPointId, which is the ID of the refreshment.
   - Cited name: `pRefreshmentPointId`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The method insertTagRefreshmentPoint is called with the parameter pTagId, which is the ID of the tag.
   - Cited name: `pTagId`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The method insertTagRefreshmentPoint checks if the refreshment already has the tag, and if not, it adds the tag.
   - Cited name: `tag`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The method insertTagRefreshmentPoint returns true if the tag is successfully added, and false otherwise.
   - Cited name: `insertTagRefreshmentPoint`
   - Verdict: **unsupported**. Checker's reason: The method returns false if some operation is not successful, which includes the case where the tag is already present.

---

## LL-R16: false link removed

- Project: SMOS. Requirement `SMOS66`, code file `ServletLoadClassByAccademicYear` (retrieval rank 16 of 20; 3,985 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (9): `ManagerVotes`, `ServletDeleteReport`, `ServletInsertReport`, `ServletLoadReport`, `ServletLoadTeachingList`, `ServletShowReports`, `ServletShowStudentsByClass`, `ServletUpdateReport`, `Votes`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: VisualizzazioneDiUnaPagella
Attori: Direzione
Descrizione: Visualizzazione di una pagella
Precondizioni:
•	L'utente si è loggato al sistema come Direzione •	L’utente clicca sul pulsante “Pagelle online”
Sequenza degli eventi
Utente
Sistema
1. Seleziona l’anno accademico
3 . Sceglie la classe dell'alunno di cui vuole visualizzare la pagella
5. Seleziona l'alunno di cui visualizzare la pagella e il quadrimestre di interesse cliccando sul relativo tasto
2. Visualizza l’elenco delle classi presenti nel sistema con accanto un pulsante “Pagelle” associato ad ogni classe
4. Visualizza l'elenco degli alunni della classe scelta dall'utente
6. Visualizza la pagella dell'alunno scelto	riferita	al	semestre selezionato.
Postcondizioni:
• • •
Il sistema visualizza la pagella di uno studente L’utente interrompe l’operazione Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletLoadClassByAccademicYear extends HttpServlet  // Servlet utilizzata per visualizzare tutti gli anni accademici presenti nel db.
  field private static final long serialVersionUID = -3988115259356084996L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import smos.Environment;
import smos.bean.Classroom;
import smos.bean.User;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerClassroom;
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
public class ServletLoadClassByAccademicYear extends HttpServlet {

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
		String gotoPage = "./persistentDataManagement";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		Collection<Classroom> classroomList = null;
		ManagerUser managerUser = ManagerUser.getInstance();
		User loggedUser = (User) session.getAttribute("loggedUser");
		
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			}
			if ((!managerUser.isAdministrator(loggedUser)) && (!managerUser.isDirector(loggedUser))) {
				errorMessage = "L'Utente collegato non ha accesso alla "
						+ "funzionalita'!";
				gotoPage = "./error.jsp";
			}
			//Date oggi = new Date();
			// recuperiamo l'anno accademico selezionato
			int selectedAccademicYear = Integer.valueOf(pRequest.getParameter("accademicYear"));
			
			
			ManagerClassroom managerClassroom = ManagerClassroom.getInstance();
			//Calcoliamo l'elenco delle classi dell'anno accademico selezionato
			classroomList = managerClassroom.getClassroomsByAcademicYear(selectedAccademicYear);
			session.setAttribute("classroomList", classroomList);
			session.setAttribute("selectedYear", selectedAccademicYear);
			//session.removeAttribute("selectedClass");
			gotoPage +=(String) session.getAttribute("goTo");
			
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
					+ connectionException.getMessage();
			gotoPage = "./error.jsp";
			con
[... cut here; 984 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes a functionality for visualizing a student's pagella (report card), which involves selecting an academic year, a class, and a student, and then displaying the report card for the selected student.

The source code (2) is a Java servlet that handles HTTP requests and responses. Upon closer inspection, I can see that the servlet is responsible for managing user sessions, retrieving data from the database, and redirecting the user to different pages based on their role and actions.

Now, let's examine the code to see if it implements or directly takes part in implementing the functionality described in the requirement.

The servlet has a method `doGet` that handles HTTP GET requests, and it appears to be responsible for retrieving data from the database and displaying it to the user. However, upon closer inspection, I can see that the method is not directly related to the functionality described in the requirement.

The method `doGet` is used to retrieve data from the database, but it does not seem to be directly related to the functionality of visualizing a student's pagella. Instead, it appears to be a general-purpose method for retrieving data from the database.

However, I can see that the servlet has a method `doPost` that calls the `doGet` method, which suggests that the `doGet` method is used to handle both GET and POST requests.

Upon further inspection, I can see that the servlet has a method `doGet` that is used to retrieve data from the database, but it does not seem to be directly related to the functionality described in the requirement.

However, I can see that the servlet has a method `doGet` that is used to retrieve data from the database, and it has a line of code that says `// recuperiamo l'anno accademico selezionato`, which suggests that it is used to retrieve the academic year selected by the user.

I can also see that the servlet has a method `doGet` that is used to ret
[... cut here; 1174 more characters]
```

**Claims and checks**

1. Claim: The servlet is used to visualize all academic years present in the database.
   - Cited name: `ServletLoadClassByAccademicYear`
   - Verdict: **unsupported**. Checker's reason: method name

2. Claim: The servlet checks if the logged user is a director or administrator.
   - Cited name: `managerUser.isDirector(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The servlet retrieves the list of classrooms for the selected academic year.
   - Cited name: `classroomList = managerClassroom.getClassroomsByAcademicYear(selectedAccademicYear);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The servlet sets the list of classrooms as a session attribute.
   - Cited name: `session.setAttribute("classroomList", classroomList);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The servlet redirects the user to the page for selecting the class and student.
   - Cited name: `pResponse.sendRedirect(gotoPage);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-R17: false link removed

- Project: iTrust. Requirement `UC40S7`, code file `LOINCBeanValidator` (retrieval rank 19 of 20; 1,812 characters).
- In the gold standard: this link is NOT a link.
- Gold-standard files of this requirement (0): none
- Other requirements this code file is linked to in the gold standard (1): `UC15E1`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
The user selects a laboratory procedure from the calendar to read its details by clicking the ¡°Read Details¡± link beside or below the LOINC code displayed for the laboratory procedure, and then the details for the laboratory procedure shall be displayed in a new page, including laboratory procedure code, status, commentary, results, andoffice visit date when the laboratory procedure was ordered.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class LOINCBeanValidator extends BeanValidator<LOINCbean>  // Validator used to validate LOINCbean
  constructor public LOINCBeanValidator()  // The default constructor.
  method @Override public void validate(LOINCbean m) throws FormValidationException  // Performs the act of validating the bean in question, which varies depending on the type of validator.
```

**The code itself** (shown because the outline says little)

```java
package edu.ncsu.csc.itrust.validate;


import edu.ncsu.csc.itrust.beans.LOINCbean;
import edu.ncsu.csc.itrust.exception.ErrorList;
import edu.ncsu.csc.itrust.exception.FormValidationException;


/**
 * Validator used to validate LOINCbean
 */
public class LOINCBeanValidator extends BeanValidator<LOINCbean> {
	/**
	 * The default constructor.
	 */
	public LOINCBeanValidator() {
	}

	/**
	 * Performs the act of validating the bean in question, which varies depending on the
	 * type of validator.  If the validation does not succeed, a {@link FormValidationException} is thrown.
	 * 
	 * @param p A bean of the type to be validated.
	 */
	@Override
	public void validate(LOINCbean m) throws FormValidationException {
		ErrorList errorList = new ErrorList();
		if(m.getLabProcedureCode()==null || m.getComponent()==null || m.getKindOfProperty()==null){
			throw new FormValidationException("You must have a Lab Procedure Code, Component and Kind Of Property");
		}
		errorList.addIfNotNull(checkFormat("LaboratoryProcedureCode", m.getLabProcedureCode(), ValidationFormat.LOINC, false));
		errorList.addIfNotNull(checkFormat("Component", m.getComponent(), ValidationFormat.LOINC_ITEM, false));
		errorList.addIfNotNull(checkFormat("KindOfProperty", m.getKindOfProperty(), ValidationFormat.LOINC_ITEM, false));
		errorList.addIfNotNull(checkFormat("TimeAspect", m.getTimeAspect(), ValidationFormat.LOINC_ITEM, true));
		errorList.addIfNotNull(checkFormat("System", m.getSystem(), ValidationFormat.LOINC_ITEM, true));
		errorList.addIfNotNull(checkFormat("ScaleType",m.getScaleType(), ValidationFormat.LOINC_ITEM, true));
		errorList.addIfNotNull(checkFormat("MethodType", m.getMethodType(), ValidationFormat.LOINC_ITEM, true));

		if (errorList.hasErrors())
			throw new FormValidationException(errorList);
	}
}
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the source code is related to validating LOINCbean objects, which is a key component of the laboratory procedure details that the requirement describes. The source code is specifically checking the format of various fields in the LOINCbean object, which is directly related to the functionality described in the requirement.

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code validates the LOINCbean object, which includes checking the 'LabProcedureCode' field.
   - Cited name: `m.getLabProcedureCode()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code validates the LOINCbean object, which includes checking the 'Component' field.
   - Cited name: `m.getComponent()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code validates the LOINCbean object, which includes checking the 'KindOfProperty' field.
   - Cited name: `m.getKindOfProperty()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code validates the LOINCbean object, which includes checking the 'TimeAspect', 'System', 'ScaleType', and 'MethodType' fields.
   - Cited name: `m.getTimeAspect(), m.getSystem(), m.getScaleType(), m.getMethodType()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code throws a FormValidationException if any of the fields are invalid, which matches the requirement's behavior.
   - Cited name: `throw new FormValidationException(errorList)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L01: correct link lost

- Project: SMOS. Requirement `SMOS51`, code file `ServletAssignStudentClassroom` (retrieval rank 17 of 20; 4,004 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (19): `Role`, `ServletAddTeachingAsTeacher`, `ServletAssignParentStudent`, `ServletAssignRole`, `ServletAssignStudentClassroom`, `ServletDeleteUser`, `ServletInsertUser`, `ServletRemoveStudentClassroom`, `ServletRemoveTeachingAsTeacher`, `ServletReportTeachings`, `ServletShowTeacherTeachingFormByClass`, `ServletShowUserDetails`, `ServletShowUserList`, `ServletShowUserRoleForm`, `ServletShowUserTeachingForm`, `ServletUpdateUser`, `User`, `UserListItem`, `managerUser`
- Other requirements this code file is linked to in the gold standard (12): `SMOS10`, `SMOS11`, `SMOS12`, `SMOS13`, `SMOS49`, `SMOS5`, `SMOS50`, `SMOS6`, `SMOS67`, `SMOS7`, `SMOS8`, `SMOS9`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: RifiutaIscrizioneStudente
Attori: Amministratore
Descrizione: Consente all'amministratore di rifiutare l'iscrizione al sistema di uno studente
Precondizioni:
•	L'utente ha già svolto il caso d'uso “Visualizza Richieste di Iscrizione” •	L'utente clicca sul pulsante “Rifiuta” associato ad una richiesta di iscrizione
Sequenza degli eventi
Utente
Sistema
1. Elimina la richiesta di iscrizione al sistema.
2. Visualizza l'elenco delle iscrizioni ancora da attivare
Postcondizioni:
• • •
L’utente ha rifiutato una richiesta di iscrizione al sistema L'utente interrompe l'operazione Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletAssignStudentClassroom extends HttpServlet
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import java.io.IOException;
import java.sql.SQLException;
import java.util.Collection;
import java.util.Iterator;
import java.util.Vector;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

import smos.Environment;
import smos.bean.Classroom;
import smos.bean.Role;
import smos.bean.User;
import smos.bean.UserListItem;
import smos.exception.DeleteManagerException;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.exception.MandatoryFieldException;
import smos.storage.ManagerClassroom;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

public class ServletAssignStudentClassroom extends HttpServlet {

	/**
	 * 
	 */

	protected void doGet(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		String gotoPage = "./showUserList";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		ManagerUser managerUser = ManagerUser.getInstance();
		ManagerClassroom managerClassroom = ManagerClassroom.getInstance();
		User loggedUser = (User) session.getAttribute("loggedUser");

		// Verifica che l'utente abbia effettuato il login
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			}
			if ((!managerUser.isAdministrator(loggedUser))) {
				errorMessage = "L'Utente collegato non ha accesso alla "
					+ "funzionalita'!";
				gotoPage = "./error.jsp";
			}

			// Studente selezionato
			User user = (User) session.getAttribute("user");

			// anno accademico selezionato
			int academicYear = Integer.valueOf(pRequest
					.getParameter("accademicYear"));
			// id classe selezionata che e' zero se vogliamo eliminare
			// l'associazione
			int idClassroom = Integer.valueOf(pRequest.getParameter("classId"));
			Classroom p = null;
			p = managerClassroom.getClassroomByUserAcademicYear(user,academicYear);
			if (p != null)
				managerUser.removeStudentClassroom(user, p.getIdClassroom());
			if(idClassroom>0) {
				
					managerUser.assignStudentClassroom(user, idClassroom);
			}

		} catch (NumberFormatException numberFormatException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
			+ numberFormatException.getMessage();
			gotoPage = "./error.jsp";
			numberFormatException.printStackTrace();
		} catch (EntityNotFoundException entityNotFoundException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
			+ entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (SQLException SQLException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
			+ SQLException.getMessage();
			gotoPage = "./error.jsp";
			SQLException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
			+ connec
[... cut here; 1004 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes a functionality for an administrator to reject a student's registration to the system. The source code (2) is a Java servlet that handles HTTP requests and responses.

Upon closer inspection, I can see that the servlet (2) has a method `doGet` that handles requests to assign a student to a classroom. This method is called when the administrator clicks on the "Rifiuta" (Reject) button associated with a registration request.

The `doGet` method in the servlet (2) performs the following actions:

* It checks if the user is an administrator and has access to the functionality.
* It retrieves the student and academic year from the session.
* It retrieves the classroom from the database.
* It assigns the student to the classroom or removes the association if the classroom ID is zero.

Based on this analysis, I can see that the source code (2) implements the functionality described in the requirement (1). Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code file implements the functionality of removing a student's classroom association.
   - Cited name: `managerUser.removeStudentClassroom(user, p.getIdClassroom());`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code file implements the functionality of assigning a student to a classroom.
   - Cited name: `managerUser.assignStudentClassroom(user, idClassroom);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code file checks if the logged user is an administrator before allowing the operation.
   - Cited name: `if ((!managerUser.isAdministrator(loggedUser)))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code file verifies that the user has already performed the 'Visualizza Richieste di Iscrizione' use case.
   - Cited name: `if (loggedUser == null)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code file redirects the user to an error page if the operation fails.
   - Cited name: `pResponse.sendRedirect("./error.jsp");`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L02: correct link lost

- Project: SMOS. Requirement `SMOS9`, code file `ServletShowUserDetails` (retrieval rank 16 of 20; 3,423 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (19): `Role`, `ServletAddTeachingAsTeacher`, `ServletAssignParentStudent`, `ServletAssignRole`, `ServletAssignStudentClassroom`, `ServletDeleteUser`, `ServletInsertUser`, `ServletRemoveStudentClassroom`, `ServletRemoveTeachingAsTeacher`, `ServletReportTeachings`, `ServletShowTeacherTeachingFormByClass`, `ServletShowUserDetails`, `ServletShowUserList`, `ServletShowUserRoleForm`, `ServletShowUserTeachingForm`, `ServletUpdateUser`, `User`, `UserListItem`, `managerUser`
- Other requirements this code file is linked to in the gold standard (12): `SMOS10`, `SMOS11`, `SMOS12`, `SMOS13`, `SMOS49`, `SMOS5`, `SMOS50`, `SMOS51`, `SMOS6`, `SMOS67`, `SMOS7`, `SMOS8`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: EliminaUtente
Attori: Amministratore
Descrizione: Elimina un utente dal sistema
Precondizioni:
•	L’utente è loggato come amministratore • L’utente ha svolto il caso d’uso “VisualizzaDettagliUtente” e il sistema sta
visualizzando i dettagli di un utente •	L’utente clicca sul pulsante “Elimina”
Sequenza degli eventi
Utente
Sistema
1. Elimina l’utente dall’archivio
2. Visualizza l’elenco degli utenti aggiornato
Postcondizioni:
•	L’utente è stato cancellato •	Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletShowUserDetails extends HttpServlet  // Servlet utilizzata per recuperare i dettagli dell'utente.
  field private static final long serialVersionUID = 1726037792193089501L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import smos.Environment;
import smos.bean.User;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

import java.io.IOException;
import java.sql.SQLException;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

/**
 * Servlet utilizzata per recuperare i dettagli dell'utente.
 * 
 * @author Napolitano Vincenzo.
 *
 */
public class ServletShowUserDetails extends HttpServlet {

	private static final long serialVersionUID = 1726037792193089501L;

	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest, 
			HttpServletResponse pResponse) {
		String gotoPage = "./persistentDataManagement/userManagement/showUserDetails.jsp";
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

			int userId = Integer.valueOf(pRequest.getParameter("userId"));
			User user = managerUser.getUserById(userId);
			
			session.setAttribute("user",user);
		} catch (NumberFormatException numberFormatException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + numberFormatException.getMessage();
			gotoPage = "./error.jsp";
			numberFormatException.printStackTrace();
		} catch (InvalidValueException invalidValueException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + invalidValueException.getMessage();
			gotoPage = "./error.jsp";
			invalidValueException.printStackTrace();
		} catch (EntityNotFoundException entityNotFoundException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		} catch (SQLException SQLException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + SQLException.getMessage();
			gotoPage = "./error.jsp";
			SQLException.printStackTrace();
		} catch (IOException ioException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE + ioException.getMessage();
			gotoPage = "./error.jsp";
			ioException.printStackTrace();
	}
		
		session.setAttribute("errorMessage", errorMessage);
		try {
			pResponse.sendRedirect(gotoP
[... cut here; 422 more characters]
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement is for the "EliminaUtente" (Delete User) functionality, which involves an administrator deleting a user from the system. The steps described in the requirement include:

1. Elimina l’utente dall’archivio (Delete the user from the archive)
2. Visualizza l’elenco degli utenti aggiornato (Display the updated list of users)

The source code is for a Servlet called "ServletShowUserDetails", which is used to retrieve the details of a user. However, upon analyzing the code, we can see that it is not directly related to the "EliminaUtente" functionality. The code is actually used to display the details of a user, not to delete a user.

However, upon closer inspection, we can see that the requirement mentions that the user must be logged in as an administrator to delete a user. The source code for the ServletShowUserDetails class does have a method called "isAdministrator" which is used to check if the logged-in user is an administrator. This method is part of the ManagerUser class, which is used to manage users.

Therefore, while the source code is not directly implementing the "EliminaUtente" functionality, it is related to the requirement in that it provides the necessary functionality to check if the user is an administrator, which is a prerequisite for deleting a user.

So, while there is not a direct traceability link between the two artifacts, there is an indirect link through the common functionality of user management.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The code checks if the logged user is an administrator.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The code retrieves a user by ID from the database.
   - Cited name: `managerUser.getUserById(userId)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The code sets the retrieved user as an attribute of the session.
   - Cited name: `session.setAttribute("user", user)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The code redirects the user to an error page if an exception occurs.
   - Cited name: `gotoPage = "/error.jsp"`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The code checks if the user is logged in before performing any action.
   - Cited name: `if (loggedUser == null)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L03: correct link lost

- Project: iTrust. Requirement `UC25`, code file `SurveyResultDAO` (retrieval rank 15 of 20; 5,872 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (3): `HospitalsDAO`, `SurveyResultDAO`, `ViewSurveyResultAction`
- Other requirements this code file is linked to in the gold standard (0): none
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
"A user chooses to view physician satisfaction survey results. The user provides a zip code [E1] Or a hospital code and an (optional) physician type (from a pull-down list: see data format 6.2 - general, surgeon, heart specialist, pediatrician, OB/GYN). The patient is provided with the following for each physician of that type that practices in a zip code (based upon the address/zipcode provided in UC2) that match the first three digits of the provided zip code:


Name

Address

Average number of minutes patients wait in waiting room

Average number of minutes patients wait in examination room prior to seeing physician

Average office visit satisfaction

Average satisfaction with treatment/information

Percentage of office visits for which satisfaction information is available"
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class SurveyResultDAO  // A DAO for handling all Survey results.
  field private DAOFactory factory
  field private SurveyResultBeanLoader loader
  constructor public SurveyResultDAO(DAOFactory factory)  // The typical constructor.
  method public List<SurveyResultBean> getSurveyResultsForZip(String zip, String specialty) throws DBException  // Returns all the survey results in the database that correspond to a particular zip code.
  method public List<SurveyResultBean> getSurveyResultsForHospital(String hospitalID, String specialty) throws DBException  // Returns all the survey data associated with a given hospital and a certain specialty.
```

**The code itself** (shown because the outline says little)

```java
package edu.ncsu.csc.itrust.dao.mysql;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.util.List;
import edu.ncsu.csc.itrust.DBUtil;
import edu.ncsu.csc.itrust.beans.SurveyResultBean;
import edu.ncsu.csc.itrust.beans.loaders.SurveyResultBeanLoader;
import edu.ncsu.csc.itrust.dao.DAOFactory;
import edu.ncsu.csc.itrust.exception.DBException;

/**
 * A DAO for handling all Survey results.
 * 
 * DAO stands for Database Access Object. All DAOs are intended to be reflections of the database, that is,
 * one DAO per table in the database (most of the time). For more complex sets of queries, extra DAOs are
 * added. DAOs can assume that all data has been validated and is correct.
 * 
 * DAOs should never have setters or any other parameter to the constructor than a factory. All DAOs should be
 * accessed by DAOFactory (@see {@link DAOFactory}) and every DAO should have a factory - for obtaining JDBC
 * connections and/or accessing other DAOs.
 */
public class SurveyResultDAO {
	private DAOFactory factory;
	private SurveyResultBeanLoader loader;
	
	/**
	 * The typical constructor.
	 * @param factory The {@link DAOFactory} associated with this DAO, which is used for obtaining SQL connections, etc.
	 */
	public SurveyResultDAO(DAOFactory factory) {
		this.factory = factory;
		this.loader = new SurveyResultBeanLoader();
	}
	
	/**
	 * Returns all the survey results in the database that correspond to a particular zip code.
	 * 
	 * @param zip The zipcode we are interested in as a String.
	 * @param specialty The specialty we are interested in as a String.
	 * @return A java.util.List of SurveyResultBeans.
	 * @throws DBException
	 */
	public List<SurveyResultBean> getSurveyResultsForZip(String zip, String specialty) throws DBException {
		Connection conn = null;
		PreparedStatement ps = null;

		StringBuffer sql = new StringBuffer();
		sql.append("select p.mid, p.firstname, p.lastname, p.address1, p.address2, p.city, p.state, p.zip, p.specialty, ");
		sql.append("'na' hospitalID, ");
		sql.append("avg(s.WaitingRoomMinutes) AvgWaitingRoomMinutes, ");
		sql.append("avg(s.ExamRoomMinutes) AvgExamRoomMinutes, ");
		sql.append("avg(s.VisitSatisfaction) AvgVisitSatisfaction, ");
		sql.append("avg(s.TreatmentSatisfaction) AvgTreatmentSatisfation, ");
		sql.append("count(*) / ");
		sql.append("	(select count(*) from personnel p1, officevisits v1 ");
		sql.append("	 where v1.hcpid = p1.mid ");
		sql.append("	 and substr(p1.zip,1,3) = ? ");
		sql.append("	 and p1.mid = p.mid) * 100 PercentSatisfactionResults ");
		sql.append("from ovsurvey s, personnel p, officevisits v ");
		sql.append("where s.visitid = v.id ");
		sql.append("and v.hcpid = p.mid ");
		sql.append("and substr(p.zip,1,3) = ? ");
		if (!specialty.equals(SurveyResultBean.ANY_SPECIALTY))
			sql.append("and specialty = ?");
		sql.append("group by p.mid, p.firstname, p.lastname, p.address1, p.address2, p.city, p.state, p.zip, hospitalID ");
		if (!spe
[... cut here; 2871 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the requirement describes a user interface that allows users to view physician satisfaction survey results by providing a zip code or a hospital code and an optional physician type. The requirement also describes the data that should be displayed for each physician, including name, address, average waiting room minutes, average examination room minutes, average office visit satisfaction, average satisfaction with treatment/information, and percentage of office visits for which satisfaction information is available.

The source code, on the other hand, appears to be a DAO (Data Access Object) class that handles survey results. The class has two methods: `getSurveyResultsForZip` and `getSurveyResultsForHospital`, which retrieve survey results for a particular zip code or hospital, respectively.

Upon closer inspection, I can see that the `getSurveyResultsForZip` method in the source code matches the requirement's description of displaying survey results for a particular zip code. The method constructs a SQL query that retrieves the required data from the database and returns it as a list of `SurveyResultBean` objects.

Therefore, I conclude that there is a traceability link between the requirement and the source code.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The method getSurveyResultsForZip(String zip, String specialty) returns a list of SurveyResultBeans, which contain the name, address, and average satisfaction ratings for physicians in the specified zip code and specialty.
   - Cited name: `SurveyResultBean`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The method getSurveyResultsForZip(String zip, String specialty) groups the results by physician, which matches the requirement that the patient is provided with the results for each physician of the specified type that practices in the zip code.
   - Cited name: `group by p.mid`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The method getSurveyResultsForZip(String zip, String specialty) includes the average number of minutes patients wait in the waiting room and examination room, which matches the requirement.
   - Cited name: `avg(s.WaitingRoomMinutes)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The method getSurveyResultsForZip(String zip, String specialty) includes the average office visit satisfaction and average satisfaction with treatment/information, which matches the requirement.
   - Cited name: `avg(s.VisitSatisfaction)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The method getSurveyResultsForZip(String zip, String specialty) includes the percentage of office visits for which satisfaction information is available, which matches the requirement.
   - Cited name: `PercentSatisfactionResults`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L04: correct link lost

- Project: SMOS. Requirement `SMOS2`, code file `ServletAlterPersonalDate` (retrieval rank 4 of 20; 4,122 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (7): `Role`, `ServletAlterPersonalDate`, `ServletLogin`, `ServletLogout`, `User`, `UserListItem`, `managerUser`
- Other requirements this code file is linked to in the gold standard (3): `SMOS1`, `SMOS3`, `SMOS4`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: LoginErrato
Attori: Utente registrato
Descrizione: Si verifica quando l’utente ha inserito dati di autenticazione errati.
Precondizioni:
•	I dati forniti per il login non sono corretti
Sequenza degli eventi
Utente
Sistema
1.	Visualizza il form di login
Postcondizioni:
•	L’utente può riprovare ad effettuare il login
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletAlterPersonalDate extends HttpServlet  // Servlet di modifica Password dell'utente loggato.
  field private static final long serialVersionUID = 1L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import java.io.IOException;
import java.sql.SQLException;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

import smos.Environment;
import smos.bean.User;
import smos.exception.DuplicatedEntityException;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.exception.MandatoryFieldException;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;
/**
 * Servlet di modifica Password dell'utente loggato.
 * 
 * @author Napolitano Vincenzo.
 * 
 */
public class ServletAlterPersonalDate extends HttpServlet {

	private static final long serialVersionUID = 1L;
	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest, 
			HttpServletResponse pResponse) {
		String gotoPage = "showUserList";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		ManagerUser managerUser = ManagerUser.getInstance();
		User user = (User) session.getAttribute("loggedUser");
		
		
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
			
	
			//verifichiamo che la login sia unica.
			if (managerUser.existsLogin(user))
				throw new InvalidValueException("La login inserita esiste gia'. Inserire una nuova login.");
			user.setPassword(pRequest.getParameter("pass"));
			//aggiorniamo
			if (!managerUser.exists(user)){
				managerUser.update(user);
			}else {
				int userId = managerUser.getUserId(user);
				if (user.getId()==userId)
					managerUser.update(user);
				else 
					throw new DuplicatedEntityException("Utente gi  esistente");
			}
			
		} catch (SQLException SQLException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + SQLException.getMessage();
			gotoPage = "./error.jsp";
			SQLException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		}  catch (EntityNotFoundException entityNotFoundException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (MandatoryFieldException mandatoryFieldException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + mandatoryFieldException.getMessage();
			gotoPage = "./error.jsp";
			mandatoryFieldException.printStackTrace();
		} catch (InvalidValueException invalidValue
[... cut here; 1120 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement (1) and the source code (2), I can see that the requirement describes a scenario where the user has entered incorrect login credentials, and the system should display an error message and allow the user to try again.

The source code (2) is a Java servlet that handles user login and password management. The `doGet` method is responsible for handling the login form submission, and it checks if the user has entered correct login credentials. If the credentials are incorrect, it redirects the user to an error page.

Based on the definition provided, I can see that the source code (2) implements the functionality described in the requirement (1), specifically the error handling and login form submission.

Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code implements a login functionality that checks for incorrect user credentials.
   - Cited name: `existsLogin(user)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code displays an error message when the user credentials are incorrect.
   - Cited name: `errorMessage`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code allows the user to retry the login after displaying the error message.
   - Cited name: `gotoPage`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code checks for the existence of the user before updating their login credentials.
   - Cited name: `exists(user)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code handles exceptions that may occur during the login process, such as SQL and connection exceptions.
   - Cited name: `SQLException`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L05: correct link lost

- Project: SMOS. Requirement `SMOS9`, code file `ServletDeleteUser` (retrieval rank 3 of 20; 4,316 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (19): `Role`, `ServletAddTeachingAsTeacher`, `ServletAssignParentStudent`, `ServletAssignRole`, `ServletAssignStudentClassroom`, `ServletDeleteUser`, `ServletInsertUser`, `ServletRemoveStudentClassroom`, `ServletRemoveTeachingAsTeacher`, `ServletReportTeachings`, `ServletShowTeacherTeachingFormByClass`, `ServletShowUserDetails`, `ServletShowUserList`, `ServletShowUserRoleForm`, `ServletShowUserTeachingForm`, `ServletUpdateUser`, `User`, `UserListItem`, `managerUser`
- Other requirements this code file is linked to in the gold standard (12): `SMOS10`, `SMOS11`, `SMOS12`, `SMOS13`, `SMOS49`, `SMOS5`, `SMOS50`, `SMOS51`, `SMOS6`, `SMOS67`, `SMOS7`, `SMOS8`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: EliminaUtente
Attori: Amministratore
Descrizione: Elimina un utente dal sistema
Precondizioni:
•	L’utente è loggato come amministratore • L’utente ha svolto il caso d’uso “VisualizzaDettagliUtente” e il sistema sta
visualizzando i dettagli di un utente •	L’utente clicca sul pulsante “Elimina”
Sequenza degli eventi
Utente
Sistema
1. Elimina l’utente dall’archivio
2. Visualizza l’elenco degli utenti aggiornato
Postcondizioni:
•	L’utente è stato cancellato •	Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletDeleteUser extends HttpServlet  // Servlet utilizzata per eliminare un utente.
  field private static final long serialVersionUID = -7693860059069872995L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import smos.Environment;
import smos.bean.User;
import smos.bean.UserListItem;
import smos.exception.DeleteAdministratorException;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.exception.MandatoryFieldException;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

import java.io.IOException;
import java.sql.SQLException;
import java.util.Collection;
import java.util.Iterator;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

/**
 * Servlet utilizzata per eliminare un utente.
 * 
 * @author Napolitano Vincenzo.
 * 
 */
public class ServletDeleteUser extends HttpServlet {

	private static final long serialVersionUID = -7693860059069872995L;

	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		String gotoPage = "showUserList";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		Collection<UserListItem> manager = null;
		Iterator<UserListItem> it = null;
		User loggedUser = (User) session.getAttribute("loggedUser");
		ManagerUser managerUser = ManagerUser.getInstance();

		// Verifica che l'utente abbia effettuato il login
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			}
			if ((!managerUser.isAdministrator(loggedUser)) &&
					(!managerUser.isAdministrator(loggedUser))) {
				errorMessage =  "L'Utente collegato non ha accesso alla " +
						"funzionalita'!";
				gotoPage = "./error.jsp";
			}
		
			User user = (User) session.getAttribute("user");
			//cancella utente se non   amministratore
			if(!managerUser.isAdministrator(user)) {
				managerUser.delete(user);
			}
			//controllo se l'utente   amministratore e se ce ne sono degli altri
			else {
				manager = managerUser.getAdministrators();
				it = manager.iterator();
				it.next();
				if (it.hasNext()) {
					managerUser.delete(user);
				}
				else
					throw new DeleteAdministratorException ();
			}
			
		} catch (EntityNotFoundException entityNotFoundException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		} catch (SQLException SQLException) {
			errorMessage = Environment.DEFAULT_ERROR_MESSAGE
					+ SQLException.getMessage();
			gotoPage = "./error.jsp";
			SQLException.printStackTrace();
		} catch (MandatoryFieldException mandatoryFieldException) {
			errorMessage = Environm
[... cut here; 1315 more characters]
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement is for a feature called "EliminaUtente" (Delete User), which allows an administrator to delete a user from the system. The requirement describes the preconditions, sequence of events, and postconditions for this feature.

The source code is for a servlet called "ServletDeleteUser", which appears to be responsible for handling the deletion of a user from the system. The code includes methods for handling HTTP requests and responses, as well as interactions with other classes and methods to perform the deletion.

Upon analyzing the source code, we can see that it matches the functionality described in the requirement. The code includes checks for the administrator's permissions, retrieval of the user to be deleted, and deletion of the user from the system. The code also handles exceptions and errors that may occur during the deletion process.

Therefore, based on the analysis, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The code checks if the logged user is an administrator.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The code checks if there are other administrators in the system.
   - Cited name: `manager = managerUser.getAdministrators();`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The code deletes the user from the system if the logged user is an administrator.
   - Cited name: `managerUser.delete(user);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The code redirects the user to the user list page after deleting the user.
   - Cited name: `pResponse.sendRedirect(gotoPage);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The code handles exceptions that may occur during the deletion process.
   - Cited name: `catch (EntityNotFoundException entityNotFoundException) {`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L06: correct link lost

- Project: SMOS. Requirement `SMOS31`, code file `ServletUpdateRegister` (retrieval rank 3 of 20; 7,321 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (17): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `Note`, `RegisterLine`, `ServletComputateStatistics`, `ServletDeleteJustify`, `ServletDeleteNote`, `ServletInsertJustify`, `ServletInsertNewNote`, `ServletShowJustifyDetails`, `ServletShowJustifyList`, `ServletShowNoteDetails`, `ServletShowRegister`, `ServletUpdateJustify`, `ServletUpdateRegister`
- Other requirements this code file is linked to in the gold standard (20): `SMOS27`, `SMOS28`, `SMOS29`, `SMOS30`, `SMOS32`, `SMOS33`, `SMOS34`, `SMOS35`, `SMOS36`, `SMOS37`, `SMOS38`, `SMOS39`, `SMOS40`, `SMOS41`, `SMOS42` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: ModificaAssenza
Attori: Amministratore
Descrizione: Modifica delle assenze da parte dell'Amministratore. La modifica è da intendersi come inserimento/cancellazione dell’assenza.
Precondizioni:
• • •
L'utente deve essere loggato al sistema come Amministratore L'utente ha svolto il caso d'uso “VisualizzaDettagliSingoloRegistro” Seleziona la data in cui desidera modificare un’assenza
Sequenza degli eventi
Utente
Sistema
2. Modifica l'assenza (Inserisce o Elimina) e clicca “Salva”
1. Aggiorna la schermata in base alla data selezionata
3. Invia i dati modificati al server. Il sistema invia una e-mail di rettifica al genitore dell'alunno.
Postcondizioni:
• Il sistema ha modificato l'assenza selezionata ed ha inviato ai genitori una notifica della modifica. Il sistema rimane sulla schermata del registro.
•	L’amministratore interrompe l’operazione •	Connessione al server SMOS interrotta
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
After analyzing the requirement and the source code, I can see that the requirement describes a functionality for an administrator to modify absences, which is a specific feature of the system. The source code, on the other hand, is a servlet that handles HTTP requests and responses, and it appears to be responsible for updating the register of a particular class on a specific date.

Upon closer inspection, I can see that the servlet `ServletUpdateRegister` has a method `doGet` that is responsible for updating the register of a class on a specific date. This method is called when the administrator submits a request to modify an absence. The method retrieves the necessary data from the request, updates the register accordingly, and then redirects the user to a new page.

Based on this analysis, I can conclude that there is a traceability link between the requirement and the source code. The source code implements the functionality described in the requirement, specifically the ability for an administrator to modify absences.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The code checks if the logged user is an administrator.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The code retrieves the date parameter from the request.
   - Cited name: `Date date = Utility.String2Date(pRequest.getParameter("date"))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The code retrieves the absences and delays parameters from the request.
   - Cited name: `absences = pRequest.getParameterValues("absences"); delays = pRequest.getParameterValues("delays")`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The code updates or inserts absences in the database.
   - Cited name: `managerRegister.insertAbsence(tmpAbsence); managerRegister.updateAbsence(tmpAbsence)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The code updates or inserts delays in the database.
   - Cited name: `managerRegister.insertDelay(tmpDelay); managerRegister.updateDelay(tmpDelay)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L07: correct link lost

- Project: SMOS. Requirement `SMOS33`, code file `ServletShowJustifyList` (retrieval rank 13 of 20; 3,669 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (17): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `Note`, `RegisterLine`, `ServletComputateStatistics`, `ServletDeleteJustify`, `ServletDeleteNote`, `ServletInsertJustify`, `ServletInsertNewNote`, `ServletShowJustifyDetails`, `ServletShowJustifyList`, `ServletShowNoteDetails`, `ServletShowRegister`, `ServletUpdateJustify`, `ServletUpdateRegister`
- Other requirements this code file is linked to in the gold standard (20): `SMOS27`, `SMOS28`, `SMOS29`, `SMOS30`, `SMOS31`, `SMOS32`, `SMOS34`, `SMOS35`, `SMOS36`, `SMOS37`, `SMOS38`, `SMOS39`, `SMOS40`, `SMOS41`, `SMOS42` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: EliminaRitardo
Attori: Amministratore
Descrizione: Eliminazione di un ritardo da parte dell'Amministratore
Precondizioni:
• • •
L'utente deve essere loggato al sistema come Amministratore L'utente ha svolto il caso d'uso “VisualizzaDettagliSingoloRegistro” Seleziona la data in cui desidera eliminare un ritardo.
Sequenza degli eventi
Utente
Sistema
2. Elimina l’entrata in ritardo di uno studente e clicca “Salva”
1. Aggiorna la schermata in base alla data selezionata
3.	Elimina	l’entrata	in	ritardo dall’archivio.
Postcondizioni:
• Il sistema ha eliminato il ritardo. Il sistema rimane sulla schermata del registro.
•	L’amministratore interrompe l’operazione •	Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletShowJustifyList extends HttpServlet
  field private static final long serialVersionUID = -6666791203700528449L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.registerManagement;

import java.io.IOException;
import java.sql.SQLException;
import java.util.Collection;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

import smos.Environment;
import smos.bean.Absence;
import smos.bean.Classroom;
import smos.bean.User;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerRegister;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

public class ServletShowJustifyList extends HttpServlet {

	/**
	 * 
	 */
	private static final long serialVersionUID = -6666791203700528449L;

	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest, 
			HttpServletResponse pResponse) {
		
		String gotoPage = "./registerManagement/showJustifyList.jsp";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		
		ManagerUser managerUser = ManagerUser.getInstance();
		ManagerRegister  managerRegister= ManagerRegister.getInstance();
		
		User loggedUser = (User) session.getAttribute("loggedUser");
		
		
		String student =pRequest.getParameter("student");
		
		int st = Integer.parseInt(student);
		Classroom classroom=(Classroom)session.getAttribute("classroom");
		
		
		
		
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			} 
			if ((!managerUser.isAdministrator(loggedUser)) && (!managerUser.isDirector(loggedUser))) {
				errorMessage =  "L'Utente collegato non ha accesso alla " +
						"funzionalita'!";
				gotoPage = "./error.jsp";
			} 
			
			User userStudent=managerUser.getUserById(st);
			
			Collection<Absence> absenceList =(Collection<Absence>)managerRegister.getAbsenceByIDUserAndAcademicYear(st, classroom.getAcademicYear());
			session.setAttribute("absenceList", absenceList);
			session.setAttribute("utente", userStudent);
				
		} catch (EntityNotFoundException entityNotFoundException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		} catch (SQLException sqlException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + sqlException.getMessage();
			gotoPage = "./error.jsp";
			sqlException.printStackTrace();
		} catch (InvalidValueException invalidValueException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + invalidValueException.getMessage();
			gotoPage = "./error.jsp";
			invalidValueException.printStackTrace();
		} catch (IOException ioException) {
			errorM
[... cut here; 668 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement (1) and the source code (2), I can see that the requirement describes the functionality of eliminating a delay by an Administrator, while the source code (2) is related to a servlet that handles the display of a justify list for a student.

Although the requirement mentions the Administrator's action of eliminating a delay, the source code (2) does not directly implement this functionality. Instead, it seems to be related to displaying a justify list for a student, which is a different functionality.

However, upon closer inspection, I notice that the requirement mentions the step "Elimina l’entrata in ritardo di uno studente e clicca “Salva”" which is related to eliminating a delay for a student. The source code (2) does not directly implement this functionality, but it does handle the display of a justify list for a student, which is a related concept.

Given the definition of a traceability link, I would say that there is a traceability link between the requirement (1) and the source code (2) because the source code (2) indirectly takes part in implementing the functionality described in the requirement (1), specifically the part related to eliminating a delay for a student.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The code checks if the logged user is an administrator or director.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The code retrieves the absence list for a specific user and academic year.
   - Cited name: `managerRegister.getAbsenceByIDUserAndAcademicYear(st, classroom.getAcademicYear())`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The code sets the absence list as a session attribute.
   - Cited name: `session.setAttribute("absenceList", absenceList)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The code sets the user as a session attribute.
   - Cited name: `session.setAttribute("utente", userStudent)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The code redirects the user to the error page if an exception occurs.
   - Cited name: `gotoPage = ./error.jsp`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L08: correct link lost

- Project: SMOS. Requirement `SMOS16`, code file `ManagerClassroom` (retrieval rank 3 of 20; 17,962 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (20): `Address`, `Classroom`, `ManagerAddress`, `ManagerClassroom`, `ManagerTeaching`, `ServletAddRemoveTeachingsAsAddress`, `ServletAddressTeachings`, `ServletDeleteAddress`, `ServletDeleteClassroom`, `ServletDeleteTeaching`, `ServletInsertAddress`, `ServletInsertClassroom`, `ServletInsertTeaching`, `ServletShowAddressDetails`, `ServletShowAddressList`, `ServletShowClassroomDetails`, `ServletShowClassroomList`, `ServletShowTeachingDetails`, `ServletUpdateTeaching`, `Teaching`
- Other requirements this code file is linked to in the gold standard (12): `SMOS14`, `SMOS15`, `SMOS17`, `SMOS18`, `SMOS19`, `SMOS20`, `SMOS21`, `SMOS22`, `SMOS23`, `SMOS24`, `SMOS25`, `SMOS26`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: EliminaClasse
Attori: Amministratore
Descrizione: Elimina una classe dall’archivio
Precondizioni:
• • • •
L’utente è loggato al sistema come Amministratore L’utente ha eseguito il caso d’uso “VisualizzaDettagliClasse” L’utente visualizza le informazione dettagliate di una classe L’utente Clicca sul pulsante “Elimina”
Sequenza degli eventi
Utente
Sistema
1.	Elimina la classe dall’archivio
2.	Visualizza l’elenco delle classi aggiornato
Postcondizioni:
•	L’utente ha eliminato una classe •	Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ManagerClassroom
  field private static ManagerClassroom instance  // Classe che gestiste le classi dell'istituto
  field public static final String TABLE_CLASSROOM = "classroom"
  field public static final String TABLE_ADDRESS ="address"
  field public static final String TABLE_TEACHER_HAS_CLASSROOM = "teacher_has_classroom"
  field public static final String TABLE_STUDENT_HAS_CLASSROOM = "student_has_classroom"
  constructor private ManagerClassroom()
  method public static synchronized ManagerClassroom getInstance()  // Ritorna la sola istanza della classe esistente.
  method public synchronized boolean exists (Classroom pClassroom) throws MandatoryFieldException, ConnectionException, SQLException  // Verifica se la classe data in input è nel database
  method public synchronized void insert(Classroom pClassroom) throws MandatoryFieldException, ConnectionException, SQLException, EntityNotFoundException, InvalidValueException  // Inserisce l'oggetto di tipo classe nel database
  method public synchronized void update (Classroom pClassroom) throws ConnectionException, SQLException, EntityNotFoundException, MandatoryFieldException  // Aggiorna le statistiche di una classe
  method public synchronized void delete (Classroom pClassroom) throws ConnectionException, SQLException, EntityNotFoundException, MandatoryFieldException, InvalidValueException  // Cancella una classe dal database
  method public synchronized Collection<Classroom> getClassroomsByStudent(User pUser) throws EntityNotFoundException, ConnectionException, SQLException, InvalidValueException, MandatoryFieldException
  method public synchronized Classroom getClassroomByID(int pId) throws EntityNotFoundException, ConnectionException, SQLException, InvalidValueException  // Restituisce la classe che ha l'ID passato
  method public synchronized Collection<Classroom> getClassroomsByAcademicYear(int pAcademicYear) throws EntityNotFoundException, ConnectionException, SQLException, InvalidValueException  // Restituisce una collezione di classi dello stesso anno accademico
  method public synchronized Collection<Integer> getAcademicYearList() throws EntityNotFoundException, ConnectionException, SQLException, InvalidValueException
  method public synchronized Classroom getClassroomByUserAcademicYear(User pUser, int pAcademicYear) throws EntityNotFoundException, ConnectionException, SQLException, InvalidValueException, MandatoryFieldException
  method public synchronized Collection<Classroom
[... cut here; 882 more characters]
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code.

The requirement is to "Elimina una classe dall’archivio" (Delete a class from the archive). The steps involved in this requirement are:

1. The user is logged in as an administrator.
2. The user has executed the "VisualizzaDettagliClasse" (View Class Details) use case.
3. The user views the detailed information of a class.
4. The user clicks on the "Elimina" (Delete) button.

The source code is the "ManagerClassroom" class, which is responsible for managing classes in the database.

After analyzing the source code, we can see that there is a method called "delete" that takes a "Classroom" object as a parameter. This method is responsible for deleting a class from the database.

Now, let's compare the requirement with the source code. We can see that the "delete" method in the source code corresponds to the "Elimina" (Delete) button in the requirement. Therefore, we can conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The method delete(Classroom pClassroom) is called with a Classroom object that has a valid idClassroom.
   - Cited name: `pClassroom.getIdClassroom() <= 0`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The method delete(Classroom pClassroom) executes a SQL query to delete the classroom from the database.
   - Cited name: `Utility.executeOperation(connect, sql)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The SQL query executed by the method delete(Classroom pClassroom) matches the SQL query described in the requirement.
   - Cited name: `DELETE FROM `
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The method delete(Classroom pClassroom) is called with a Classroom object that has a valid idClassroom, which is used to identify the classroom to be deleted.
   - Cited name: `pClassroom.getIdClassroom()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The method delete(Classroom pClassroom) is called with a Classroom object that has a valid idClassroom, which is used to identify the classroom to be deleted.
   - Cited name: `pClassroom.getIdClassroom()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L09: correct link lost

- Project: iTrust. Requirement `UC5S2`, code file `TransactionDAO` (retrieval rank 2 of 20; 10,764 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (1): `TransactionDAO`
- Other requirements this code file is linked to in the gold standard (7): `UC10S2`, `UC12`, `UC1S1`, `UC4S4`, `UC5S1`, `UC8S1`, `UC8S2`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
For creating, viewing, modifying, or deleting information, the following information is recorded: the MID of the logged in user, any appropriate secondary MID of the user whose information is being accessed, a transaction type corresponding to the given action, and the current timestamp.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class TransactionDAO  // Used for the logging mechanism.
  field private DAOFactory factory
  field private TransactionBeanLoader loader = new TransactionBeanLoader()
  field private OperationalProfileLoader operationalProfileLoader = new OperationalProfileLoader()
  constructor public TransactionDAO(DAOFactory factory)  // The typical constructor.
  method public List<TransactionBean> getAllTransactions() throws DBException  // Returns the whole transaction log
  method public void logTransaction(TransactionType type, long loggedInMID) throws DBException  // Log a transaction, just giving it the person who is logged in and the type
  method public void logTransaction(TransactionType type, long loggedInMID, long secondaryMID, String addedInfo) throws DBException  // Log a transaction, with all of the info.
  method public List<TransactionBean> getAllRecordAccesses(long patientID, boolean getByRole) throws DBException  // Return a list of all transactions in which an HCP accessed the given patient's record
  method public List<TransactionBean> getTransactionsFor(String loggedInRole, String secondaryRole, Date begin, Date end, TransactionType type) throws DBException  // The Most Thorough Fetch
  method public List<TransactionBean> getRecordAccesses(long patientID, java.util.Date lower, java.util.Date upper, boolean getByRole) throws DBException  // Return a list of all transactions in which an HCP accessed the given patient's record, within the dates
  method public OperationalProfile getOperationalProfile() throws DBException  // Returns the operation profile
  method private List<TransactionBean> addAndSortRoles(List<TransactionBean> tbList, long patientID, boolean sortByRole) throws DBException
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the requirement describes the functionality of recording information for creating, viewing, modifying, or deleting information, including the MID of the logged in user, any appropriate secondary MID of the user whose information is being accessed, a transaction type corresponding to the given action, and the current timestamp.

The source code is a Java class called TransactionDAO, which is responsible for logging transactions in a database. The class has several methods for logging transactions, including getAllTransactions, logTransaction, getAllRecordAccesses, getTransactionsFor, getRecordAccesses, and getOperationalProfile.

Upon closer inspection, I can see that the source code implements the functionality described in the requirement. The logTransaction method, for example, takes in the MID of the logged in user, the type of transaction, and any additional information, and logs the transaction in the database. The getAllTransactions method returns a list of all transactions in the database.

Therefore, I conclude that there is a traceability link between the requirement and the source code.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code contains a method called logTransaction that takes a TransactionType enum as a parameter.
   - Cited name: `TransactionType`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code contains a method called logTransaction that takes a loggedInMID parameter, which is a long.
   - Cited name: `loggedInMID`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code contains a method called logTransaction that takes a secondaryMID parameter, which is a long.
   - Cited name: `secondaryMID`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code contains a method called logTransaction that takes an addedInfo parameter, which is a String.
   - Cited name: `addedInfo`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code contains a method called logTransaction that takes a transactionCode parameter, which is an int.
   - Cited name: `transactionCode`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L10: correct link lost

- Project: iTrust. Requirement `UC17S1`, code file `VisitRemindersDAO` (retrieval rank 16 of 20; 8,178 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (2): `GetVisitRemindersAction`, `VisitRemindersDAO`
- Other requirements this code file is linked to in the gold standard (2): `UC17S2`, `UC17S3`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
" An alive patient who has not had an office visit for more than one year and who has been diagnosed with

diabetes mellitus [is diagnosed with ICD code beginning with 250]

asthma [is diagnosed with ICD code beginning with 493], or

circulatory-system disease [is diagnosed with an ICD code between 390 and 459 inclusive]"
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class VisitRemindersDAO  // Used for queries related to patient reminders DAO stands for Database Access Object.
  field private DAOFactory factory
  constructor public VisitRemindersDAO(DAOFactory factory)  // The typical constructor.
  method public List<VisitReminderReturnForm> getPatients(long hcpid) throws DBException  // Returns a list of patients associated with a given HCP.
  method public List<VisitReminderReturnForm> getDiagnosedVisitNeeders(long hcpid) throws DBException  // Returns a list of patients who need a visit for this HCP.
  method public List<VisitReminderReturnForm> getFluShotDelinquents(long hcpid) throws DBException  // Returns a list of old people who need a flu shot CURRENT SPEC: Alive patient, over 50 years old, no flu shot - 90656, 90658, 90660 a) during the months 09 - 12 of current calendar year if in 09 - 12 b
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code.

The requirement states: "An alive patient who has not had an office visit for more than one year and who has been diagnosed with diabetes mellitus [is diagnosed with ICD code beginning with 250] asthma [is diagnosed with ICD code beginning with 493], or circulatory-system disease [is diagnosed with an ICD code between 390 and 459 inclusive]".

The source code is a Java class called VisitRemindersDAO, which contains methods for retrieving patients who need a visit. One of the methods is getDiagnosedVisitNeeders, which retrieves patients who have been diagnosed with diabetes, asthma, or circulatory-system disease.

Based on the requirement and the source code, we can see that the source code implements the functionality described in the requirement. The getDiagnosedVisitNeeders method retrieves patients who match the criteria specified in the requirement, including patients who have been diagnosed with diabetes mellitus (ICD code beginning with 250), asthma (ICD code beginning with 493), or circulatory-system disease (ICD code between 390 and 459 inclusive).

Therefore, there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code implements the requirement by checking if a patient has been diagnosed with diabetes mellitus (ICD code beginning with 250).
   - Cited name: `ovd.ICDCode BETWEEN ? AND ?`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code implements the requirement by checking if a patient has been diagnosed with asthma (ICD code beginning with 493).
   - Cited name: `ovd.ICDCode BETWEEN ? AND ?`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code implements the requirement by checking if a patient has been diagnosed with circulatory-system disease (ICD code between 390 and 459 inclusive).
   - Cited name: `ovd.ICDCode BETWEEN ? AND ?`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code implements the requirement by checking if a patient has had an office visit for more than one year.
   - Cited name: `ov.visitDate <= DATE_SUB(CURDATE(), INTERVAL 1 YEAR)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code implements the requirement by checking if a patient is alive.
   - Cited name: `p.DateOfDeath is null`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L11: correct link lost

- Project: iTrust. Requirement `UC34S5`, code file `AddRemoteMonitoringDataAction` (retrieval rank 5 of 20; 4,925 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (4): `AddRemoteMonitoringDataAction`, `AuthDAO`, `RemoteMonitoringDAO`, `ViewMyRemoteMonitoringListAction`
- Other requirements this code file is linked to in the gold standard (2): `UC34S2`, `UC34S6`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
A UAP can select to report physiologic measurements. He/she is presented with a list of the patients whose at least one physiologic data type is specified to be under monitoring and for whom he/she is allowed to report measurements. He or she can select a patient and then enter data. He or she can report the blood pressure (systolic and diastolic) [E2] and/or glucose levels [E3] for the patient. The input data, a timestamp, and the fact the the status was reported by ¡°case manager¡± and their MID are saved. Only the applicable input entries (those whose corresponding data types of the patient are specified to be under monitoring) are displayed to the UAP.
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class AddRemoteMonitoringDataAction  // Handles adding remote monitoring patient data to the database
  field private RemoteMonitoringDataBeanValidator validator = new RemoteMonitoringDataBeanValidator()
  field private RemoteMonitoringDAO rmDAO
  field private TransactionDAO transDAO
  field private AuthDAO authDAO
  field private long loggedInMID
  field private long patientMID
  constructor public AddRemoteMonitoringDataAction(DAOFactory factory, long loggedInMID, long patientMID)  // Constructor
  method public void addRemoteMonitoringData(int glucoseLevel) throws DBException, FormValidationException,iTrustException  // Adds a patients remote monitoring data to the database.
  method public void addRemoteMonitoringData(int systolicBloodPressure, int diastolicBloodPressure) throws DBException, FormValidationException,iTrustException  // Adds a patients remote monitoring data to the database.
  method public void addRemoteMonitoringData(int systolicBloodPressure, int diastolicBloodPressure, int glucoseLevel) throws DBException, FormValidationException,iTrustException  // Adds a patients remote monitoring data to the database.
  method public String getPatientName(long pid) throws DBException, iTrustException  // returns the patient name
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the requirement and the source code, I can see that the source code is implementing the functionality described in the requirement. Specifically, the source code is handling the addition of remote monitoring patient data to the database, which is exactly what the requirement describes.

The requirement mentions that a UAP can select to report physiologic measurements, and the source code has methods for adding remote monitoring data, including blood pressure and glucose levels. The source code also has a method for getting the patient name, which is mentioned in the requirement as one of the steps.

Therefore, I conclude that there is a traceability link between the requirement and the source code.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code allows a user to report blood pressure (systolic and diastolic) and/or glucose levels for a patient.
   - Cited name: `m.setSystolicBloodPressure(systolicBloodPressure); m.setDiastolicBloodPressure(diastolicBloodPressure);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code stores the input data, a timestamp, and the fact that the status was reported by a 'case manager' and their MID.
   - Cited name: `rmDAO.storePatientData(patientMID, systolicBloodPressure, diastolicBloodPressure, glucoseLevel, role, loggedInMID);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code only displays applicable input entries (those whose corresponding data types of the patient are specified to be under monitoring).
   - Cited name: `rmDAO.storePatientData(patientMID, systolicBloodPressure, diastolicBloodPressure, glucoseLevel, role, loggedInMID);`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code saves the fact that the status was reported by a 'case manager' and their MID.
   - Cited name: `role = "case-manager";`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code allows a user to select a patient and then enter data.
   - Cited name: `public void addRemoteMonitoringData(int glucoseLevel) throws DBException, FormValidationException,iTrustException {`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L12: correct link lost

- Project: SMOS. Requirement `SMOS10`, code file `ServletAssignRole` (retrieval rank 1 of 20; 5,607 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (19): `Role`, `ServletAddTeachingAsTeacher`, `ServletAssignParentStudent`, `ServletAssignRole`, `ServletAssignStudentClassroom`, `ServletDeleteUser`, `ServletInsertUser`, `ServletRemoveStudentClassroom`, `ServletRemoveTeachingAsTeacher`, `ServletReportTeachings`, `ServletShowTeacherTeachingFormByClass`, `ServletShowUserDetails`, `ServletShowUserList`, `ServletShowUserRoleForm`, `ServletShowUserTeachingForm`, `ServletUpdateUser`, `User`, `UserListItem`, `managerUser`
- Other requirements this code file is linked to in the gold standard (12): `SMOS11`, `SMOS12`, `SMOS13`, `SMOS49`, `SMOS5`, `SMOS50`, `SMOS51`, `SMOS6`, `SMOS67`, `SMOS7`, `SMOS8`, `SMOS9`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: Assegna/RimuoviRuoliAdUnUtente
Attori: Amministratore
Descrizione: Consente di assegnare o rimuovere ruoli ad un utente
Precondizioni:
•	L’utente è loggato come amministratore • L’utente ha svolto il caso d’uso “VisualizzaDettagliUtente” e il sistema sta
visualizzando i dettagli di un utente •	L’utente clicca sul pulsante “Ruoli Utente”
Sequenza degli eventi
Utente
2. Seleziona i ruoli da assegnare o rimuovere all’utente
3. Clicca sul pulsante “Invia”
Sistema
1. Visualizza il form di gestione dei ruoli
4. Assegna o rimuove i ruoli dell’utente come indicato dall’Amministratore
Postcondizioni:
• • •
Sono modificati i ruoli dell’utente L’amministratore interrompe l’operazione Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletAssignRole extends HttpServlet  // Servlet utilizzata per assegnare uno o piu ruoli ad un utente.
  field private static final long serialVersionUID = 537330195407987283L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import smos.Environment;
import smos.bean.Role;
import smos.bean.User;
import smos.bean.UserListItem;
import smos.exception.DeleteManagerException;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

import java.io.IOException;
import java.sql.SQLException;
import java.util.Collection;
import java.util.Iterator;
import java.util.Vector;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

/**
 * Servlet utilizzata per assegnare uno o piu ruoli ad un utente.
 * 
 * @author Napolitano Vincenzo.
 * 
 */
public class ServletAssignRole extends HttpServlet {

	private static final long serialVersionUID = 537330195407987283L;
	
	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		String gotoPage = "showUserList";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		
		Collection<UserListItem> administrators = new Vector<UserListItem>();
		Iterator<UserListItem> itAdmin = null;
		
		ManagerUser managerUser = ManagerUser.getInstance();

		User loggedUser = (User) session.getAttribute("loggedUser");

		// Verifica che l'utente abbia effettuato il login
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			}
			if ((!managerUser.isAdministrator(loggedUser))) {
				errorMessage =  "L'Utente collegato non ha accesso alla " +
						"funzionalita'!";
				gotoPage = "./error.jsp";
			}
			
			User user = (User) session.getAttribute("user");
			
			administrators = managerUser.getAdministrators();
			itAdmin = administrators.iterator();
			itAdmin.next();
			
			String[] selectedRoles = pRequest.getParameterValues("selectedRoles");
			String[] unselectedRoles = pRequest.getParameterValues("unselectedRoles");
			
			if (selectedRoles != null) {
				int selectedlength = selectedRoles.length;
				for (int i = 0; i < selectedlength; i++) {
					int role = Integer.valueOf(selectedRoles[i]);
					/*
					 * controlliamo se il ruolo che stiamo assegnando e'
					 * quello di docente*/
					 
					/*if ((role == Role.TEACHER) && (!managerUser.isTeacher(user))){
						gotoPage="./loadYearForTeachings";
						
					}*/
					/*
					 * controlliamo se il ruolo che stiamo assegnando e'
					 * quello di studente*/
					/*if ((role == Role.STUDENT) && (!managerUser.isStudent(user))){
						gotoPage="./showUserList";
						
					} */
					/*
					 * controlliamo se il ruolo che stiamo assegnando e'
					 * quello di genitore*/
					/*if((role==Role.PARENT)&& (!managerUser.isParent(user))){
						gotoPage="./persistentDataManagement/userManagement/showStudentParentForm.jsp";
					}*/

[... cut here; 2606 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes a functionality for assigning or removing roles to a user, while the source code (2) is a Java servlet that implements this functionality.

The servlet (2) has a method `doGet` that handles the HTTP GET request for assigning or removing roles to a user. The method checks the user's permissions, retrieves the user's roles, and updates the roles accordingly.

Based on the definition of a traceability link, I can see that the source code (2) directly implements the functionality described in the requirement (1). Therefore, I conclude that there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code implements the functionality of assigning roles to a user.
   - Cited name: `managerUser.assignRole(user, role)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The source code implements the functionality of removing roles from a user.
   - Cited name: `managerUser.removeRole(user, role)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code checks if the user is an administrator before assigning or removing roles.
   - Cited name: `managerUser.isAdministrator(user)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code retrieves the list of administrators from the ManagerUser instance.
   - Cited name: `managerUser.getAdministrators()`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code verifies that the user has not been assigned the ADMIN role before removing it.
   - Cited name: `itAdmin.hasNext() && role == Role.ADMIN`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L13: correct link lost

- Project: SMOS. Requirement `SMOS28`, code file `ServletShowJustifyList` (retrieval rank 17 of 20; 3,669 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (17): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `Note`, `RegisterLine`, `ServletComputateStatistics`, `ServletDeleteJustify`, `ServletDeleteNote`, `ServletInsertJustify`, `ServletInsertNewNote`, `ServletShowJustifyDetails`, `ServletShowJustifyList`, `ServletShowNoteDetails`, `ServletShowRegister`, `ServletUpdateJustify`, `ServletUpdateRegister`
- Other requirements this code file is linked to in the gold standard (20): `SMOS27`, `SMOS29`, `SMOS30`, `SMOS31`, `SMOS32`, `SMOS33`, `SMOS34`, `SMOS35`, `SMOS36`, `SMOS37`, `SMOS38`, `SMOS39`, `SMOS40`, `SMOS41`, `SMOS42` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: VisualizzaDettagliSingoloRegistro
Attori: Amministratore
Descrizione: Visualizza i dettagli di uno dei registri di classe
Precondizioni:
• • •
L'utente deve essere loggato al sistema come Amministratore L’utente deve aver svolto il caso d’uso “VisualizzaElencoRegistri” Clicca sul pulsante “Dettagli” associato ad uno dei registri.
Sequenza degli eventi
Utente
Sistema
1. Visualizza a video le informazioni contenute nel registro organizzate per data. In particolare mostra, per la data odierna,	l’elenco	degli	alunni, specificando: assenti/presenti, entrate in ritardo ed un form dal quale è possibile gestire giustifiche e note disciplinari.
Postcondizioni:
•	Il sistema sta visualizzando i dettagli di un registro di classe •	Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletShowJustifyList extends HttpServlet
  field private static final long serialVersionUID = -6666791203700528449L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.registerManagement;

import java.io.IOException;
import java.sql.SQLException;
import java.util.Collection;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

import smos.Environment;
import smos.bean.Absence;
import smos.bean.Classroom;
import smos.bean.User;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerRegister;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;

public class ServletShowJustifyList extends HttpServlet {

	/**
	 * 
	 */
	private static final long serialVersionUID = -6666791203700528449L;

	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest, 
			HttpServletResponse pResponse) {
		
		String gotoPage = "./registerManagement/showJustifyList.jsp";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		
		ManagerUser managerUser = ManagerUser.getInstance();
		ManagerRegister  managerRegister= ManagerRegister.getInstance();
		
		User loggedUser = (User) session.getAttribute("loggedUser");
		
		
		String student =pRequest.getParameter("student");
		
		int st = Integer.parseInt(student);
		Classroom classroom=(Classroom)session.getAttribute("classroom");
		
		
		
		
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			} 
			if ((!managerUser.isAdministrator(loggedUser)) && (!managerUser.isDirector(loggedUser))) {
				errorMessage =  "L'Utente collegato non ha accesso alla " +
						"funzionalita'!";
				gotoPage = "./error.jsp";
			} 
			
			User userStudent=managerUser.getUserById(st);
			
			Collection<Absence> absenceList =(Collection<Absence>)managerRegister.getAbsenceByIDUserAndAcademicYear(st, classroom.getAcademicYear());
			session.setAttribute("absenceList", absenceList);
			session.setAttribute("utente", userStudent);
				
		} catch (EntityNotFoundException entityNotFoundException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		} catch (SQLException sqlException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + sqlException.getMessage();
			gotoPage = "./error.jsp";
			sqlException.printStackTrace();
		} catch (InvalidValueException invalidValueException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + invalidValueException.getMessage();
			gotoPage = "./error.jsp";
			invalidValueException.printStackTrace();
		} catch (IOException ioException) {
			errorM
[... cut here; 668 more characters]
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement and the source code to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement is for a functionality called "VisualizzaDettagliSingoloRegistro" (Visualize details of a single register) that allows an administrator to view the details of a register of class. The steps described in the requirement include:

1. Visualizing the information contained in the register, organized by date.
2. Showing the list of students who are absent or present, and those who are late.
3. Providing a form to manage justifications and disciplinary notes.

The source code is for a servlet called "ServletShowJustifyList" that appears to be responsible for handling requests related to showing the justify list of a student.

Upon analyzing the source code, we can see that it is handling a request to show the justify list of a student, which matches the functionality described in the requirement. The code is using various classes and methods to retrieve the necessary data and display it to the user.

Therefore, based on the analysis, there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code file implements the functionality of visualizing the details of a single register.
   - Cited name: `ServletShowJustifyList`
   - Verdict: **unsupported**. Checker's reason: The code only defines a servlet with methods for handling HTTP requests, but does not contain any code that would be responsible for visualizing the details of a single register.
   - Code the checker was shown:

```java
public class ServletShowJustifyList extends HttpServlet
  field private static final long serialVersionUID = -6666791203700528449L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

2. Claim: The source code file checks if the user is logged in as an administrator before proceeding.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The source code file retrieves the absence list for a specific user and academic year.
   - Cited name: `managerRegister.getAbsenceByIDUserAndAcademicYear(st, classroom.getAcademicYear())`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The source code file displays the absence list to the user.
   - Cited name: `session.setAttribute("absenceList", absenceList)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The source code file handles errors and exceptions that may occur during the execution of the code.
   - Cited name: `errorMessage = Environment.DEFAULT_ERROR_MESSAGE + entityNotFoundException.getMessage();`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L14: correct link lost

- Project: SMOS. Requirement `SMOS9`, code file `ServletAssignParentStudent` (retrieval rank 20 of 20; 5,049 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (19): `Role`, `ServletAddTeachingAsTeacher`, `ServletAssignParentStudent`, `ServletAssignRole`, `ServletAssignStudentClassroom`, `ServletDeleteUser`, `ServletInsertUser`, `ServletRemoveStudentClassroom`, `ServletRemoveTeachingAsTeacher`, `ServletReportTeachings`, `ServletShowTeacherTeachingFormByClass`, `ServletShowUserDetails`, `ServletShowUserList`, `ServletShowUserRoleForm`, `ServletShowUserTeachingForm`, `ServletUpdateUser`, `User`, `UserListItem`, `managerUser`
- Other requirements this code file is linked to in the gold standard (12): `SMOS10`, `SMOS11`, `SMOS12`, `SMOS13`, `SMOS49`, `SMOS5`, `SMOS50`, `SMOS51`, `SMOS6`, `SMOS67`, `SMOS7`, `SMOS8`
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: EliminaUtente
Attori: Amministratore
Descrizione: Elimina un utente dal sistema
Precondizioni:
•	L’utente è loggato come amministratore • L’utente ha svolto il caso d’uso “VisualizzaDettagliUtente” e il sistema sta
visualizzando i dettagli di un utente •	L’utente clicca sul pulsante “Elimina”
Sequenza degli eventi
Utente
Sistema
1. Elimina l’utente dall’archivio
2. Visualizza l’elenco degli utenti aggiornato
Postcondizioni:
•	L’utente è stato cancellato •	Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletAssignParentStudent extends HttpServlet  // Servlet che modifica il record dello studente con l'id del padre.
  field private static final long serialVersionUID = -4507225018030147979L
  method protected void doGet(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doGet
  method protected void doPost(HttpServletRequest pRequest, HttpServletResponse pResponse)  // Definizione del metodo doPost
```

**The code itself** (shown because the outline says little)

```java
package smos.application.userManagement;

import java.io.IOException;
import java.sql.SQLException;
import java.util.Collection;
import java.util.Iterator;
import java.util.Vector;

import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

import smos.Environment;
import smos.bean.User;
import smos.bean.UserListItem;
import smos.exception.EntityNotFoundException;
import smos.exception.InvalidValueException;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;
/**
 * Servlet  che modifica il record dello studente con l'id del padre.
 * 
 * @author Napolitano Vincenzo.
 * 
 */
public class ServletAssignParentStudent extends HttpServlet {

	
	private static final long serialVersionUID = -4507225018030147979L;
	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 */
	protected void doGet(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		String gotoPage = "showUserList";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		

		ManagerUser managerUser = ManagerUser.getInstance();

		User loggedUser = (User) session.getAttribute("loggedUser");
		
		// Verifica che l'utente abbia effettuato il login
		try {
			if (loggedUser == null) {
				pResponse.sendRedirect("./index.htm");
				return;
			}
			if ((!managerUser.isAdministrator(loggedUser))) {
				errorMessage =  "L'Utente collegato non ha accesso alla " +
						"funzionalita'!";
				gotoPage = "./error.jsp";
			}
			
			
			User user = (User) session.getAttribute("user");
			int idParent=user.getId();
			
			Collection<UserListItem> students = new Vector<UserListItem>();
			Iterator<UserListItem> itStu = null;
			
			students = managerUser.getStudents();
			
			
			String[] selectedStudent = pRequest.getParameterValues("selectedStudent");
			String[] unselectedStudent = pRequest.getParameterValues("unselectedStudent");
			
			if (selectedStudent != null) {
				int selectedlength = selectedStudent.length;
				UserListItem tmp = null;
				User stu=null;
				int idStudent=0;
				for (int i = 0; i < selectedlength; i++) {
					itStu = students.iterator();
					String dd = selectedStudent[i];
					idStudent=Integer.parseInt(dd);
					while(itStu.hasNext()){
						 tmp = (UserListItem)itStu.next();
						if(tmp.getId()==idStudent){	
							stu=managerUser.getUserById(tmp.getId());//recupero userStudente	
							managerUser.assignParent(stu, idParent);
						}
					}	
				}
				
			} else {
				gotoPage="./error.jsp";
			}
			if (unselectedStudent != null) {
				itStu=null;
				int unselectedlength = unselectedStudent.length;
				UserListItem tmp = null;
				User stu=null;
				int idStudent=0;
				for (int i = 0; i < unselectedlength; i++) {
					itStu = students.iterator();
					String dd = unselectedStudent[i];
					idStudent=Integer.parseInt(dd);
					while(itStu.hasNex
[... cut here; 2048 more characters]
```

**The model's classification answer** (it accepted the link)

```text
After analyzing the two artifacts, I can see that the requirement (1) describes the functionality of deleting a user from the system, while the source code (2) is a servlet that appears to be responsible for assigning a parent to a student, not deleting a user.

However, upon closer inspection, I notice that the requirement (1) mentions "Elimina l’utente dall’archivio" (Delete the user from the archive), which suggests that the user deletion functionality is related to the user management system. The source code (2) does contain classes and methods related to user management, such as `ManagerUser` and `User`.

Furthermore, the source code (2) contains a method `removeParent(stu)` which is called when an unselected student is passed as a parameter. This method is likely responsible for removing the parent-child relationship between the user and the student, which could be related to the user deletion functionality.

Therefore, while the source code (2) does not directly implement the user deletion functionality described in the requirement (1), it does contain related functionality that could be considered as part of the same user management system.

Based on this analysis, I would say that there is a traceability link between the two artifacts, but it is not a direct implementation of the requirement (1) in the source code (2). Instead, it is a related functionality that is part of the same system.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The source code file contains a class named ManagerUser.
   - Cited name: `ManagerUser`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The ManagerUser class has a method named removeParent.
   - Cited name: `removeParent`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The removeParent method is called in the doPost method of the ServletAssignParentStudent class.
   - Cited name: `doPost`
   - Verdict: **unsupported**. Checker's reason: The code does not mention the removeParent method, and the doPost method calls doGet instead.
   - Code the checker was shown:

```java
/**
	 * Definizione del metodo doPost
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doPost(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		this.doGet(pRequest, pResponse);
	}
```

4. Claim: The doPost method is called when the user clicks the 'Elimina' button.
   - Cited name: `doPost`
   - Verdict: **unsupported**. Checker's reason: The doPost method calls the doGet method, which is not related to the 'Elimina' button.
   - Code the checker was shown:

```java
/**
	 * Definizione del metodo doPost
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doPost(HttpServletRequest pRequest,
			HttpServletResponse pResponse) {
		this.doGet(pRequest, pResponse);
	}
```

5. Claim: The 'Elimina' button is part of the 'VisualizzaDettagliUtente' case of use, which is a pre-condition of the 'EliminaUtente' requirement.
   - Cited name: `VisualizzaDettagliUtente`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L15: correct link lost

- Project: SMOS. Requirement `SMOS40`, code file `ServletUpdateJustify` (retrieval rank 1 of 20; 3,707 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (17): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `Note`, `RegisterLine`, `ServletComputateStatistics`, `ServletDeleteJustify`, `ServletDeleteNote`, `ServletInsertJustify`, `ServletInsertNewNote`, `ServletShowJustifyDetails`, `ServletShowJustifyList`, `ServletShowNoteDetails`, `ServletShowRegister`, `ServletUpdateJustify`, `ServletUpdateRegister`
- Other requirements this code file is linked to in the gold standard (20): `SMOS27`, `SMOS28`, `SMOS29`, `SMOS30`, `SMOS31`, `SMOS32`, `SMOS33`, `SMOS34`, `SMOS35`, `SMOS36`, `SMOS37`, `SMOS38`, `SMOS39`, `SMOS41`, `SMOS42` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: ModificaGiustifica
Attori: Amministratore
Descrizione: Modifica di una Giustifica
Precondizioni:
•	L'utente deve essere loggato al sistema come Amministratore •	L'utente ha svolto il caso d'uso “VisualizzaDettagliGiustifica” e il sistema sta
visualizzando i dettagli di una giustifica
Sequenza degli eventi
Utente
Sistema
1. Modifica uno o più campi del form	visualizzato:	data giustifica.
2. Clicca su “Salva”
3.	Modifica	la	giustifica.
Postcondizioni:
• • •
La giustifica è stata modificata. Il sistema ritorna alla schermata del registro. L’amministratore interrompe l’operazione Connessione al server SMOS interrotta
```

**Code file outline** (declarations, member signatures, first sentence of each Javadoc)

```java
public class ServletUpdateJustify extends HttpServlet
  field private static final long serialVersionUID = 8405877983387271542L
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
import smos.bean.Justify;
import smos.bean.User;
import smos.exception.EntityNotFoundException;
import smos.exception.MandatoryFieldException;
import smos.storage.ManagerRegister;
import smos.storage.ManagerUser;
import smos.storage.connectionManagement.exception.ConnectionException;
import smos.utility.Utility;

public class ServletUpdateJustify extends HttpServlet {

	/**
	 * 
	 */
	private static final long serialVersionUID = 8405877983387271542L;
	/**
	 * Definizione del metodo doGet
	 * 
	 * @param pRequest
	 * @param pResponse
	 * 
	 */
	protected void doGet(HttpServletRequest pRequest, 
			HttpServletResponse pResponse) {
		String gotoPage = "./registerManagement/showRegister.jsp";
		String errorMessage = "";
		HttpSession session = pRequest.getSession();
		ManagerUser managerUser = ManagerUser.getInstance();
		ManagerRegister mR= ManagerRegister.getInstance();
		Justify justify = (Justify) session.getAttribute("justify");
		User loggedUser = (User) session.getAttribute("loggedUser");
		String idClassroom=(String) session.getAttribute("idClassroom");
		int id= Integer.parseInt(idClassroom);
		gotoPage+="?idClassroom="+id;
		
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
			
			
			justify.setAcademicYear(Integer.parseInt((pRequest.getParameter("academicYear"))));
			justify.setDateJustify(Utility.String2Date(pRequest.getParameter("date")));
			
			
			/*
			 * verifichiamo che la giustifica esista.
			 */
		
			if (!mR.exists(justify)){
				errorMessage="la giustifica non esiste!!";
				gotoPage = "./error.jsp";
				
			}else {//aggiorniamo
				mR.updateJustify(justify);
			}
			
		} catch (SQLException SQLException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + SQLException.getMessage();
			gotoPage = "./error.jsp";
			SQLException.printStackTrace();
		} catch (ConnectionException connectionException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + connectionException.getMessage();
			gotoPage = "./error.jsp";
			connectionException.printStackTrace();
		}  catch (EntityNotFoundException entityNotFoundException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + entityNotFoundException.getMessage();
			gotoPage = "./error.jsp";
			entityNotFoundException.printStackTrace();
		} catch (MandatoryFieldException mandatoryFieldException) {
			errorMessage =  Environment.DEFAULT_ERROR_MESSAGE + mandatoryFieldException.getMessage();
			gotoPage = "./error.jsp";
			mandatoryFieldException.printStackTrace()
[... cut here; 706 more characters]
```

**The model's classification answer** (it accepted the link)

```text
To determine if there is a traceability link between the two artifacts, we need to analyze the requirement (1) and the source code (2) to see if the code implements or directly takes part in implementing the functionality described in the requirement.

The requirement (1) is for a feature called "ModificaGiustifica" (Modify Justification), which allows an administrator to modify a justification. The requirement describes the preconditions, sequence of events, and postconditions for this feature.

The source code (2) is for a Java class called ServletUpdateJustify, which extends HttpServlet. The class has two methods: doGet and doPost. The doGet method is responsible for handling HTTP GET requests, while the doPost method is responsible for handling HTTP POST requests.

Upon analyzing the source code, we can see that the doGet method is responsible for updating a justification. It checks if the user is logged in as an administrator, and if the justification exists. If it does, it updates the justification. This matches the functionality described in the requirement (1).

Therefore, based on the analysis, there is a traceability link between the two artifacts.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The code checks if the user is logged in as an administrator.
   - Cited name: `managerUser.isAdministrator(loggedUser)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

2. Claim: The code verifies if the justify object exists in the database.
   - Cited name: `mR.exists(justify)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

3. Claim: The code updates the justify object in the database.
   - Cited name: `mR.updateJustify(justify)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The code sets the academic year and date of the justify object.
   - Cited name: `justify.setAcademicYear(Integer.parseInt((pRequest.getParameter("academicYear"))))`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The code redirects the user to the error page if the justify object does not exist.
   - Cited name: `gotoPage = ./error.jsp`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---

## LL-L16: correct link lost

- Project: SMOS. Requirement `SMOS54`, code file `ServletUpdateRegister` (retrieval rank 4 of 20; 7,321 characters).
- In the gold standard: this link is a correct link.
- Gold-standard files of this requirement (17): `Absence`, `Delay`, `Justify`, `ManagerRegister`, `Note`, `RegisterLine`, `ServletComputateStatistics`, `ServletDeleteJustify`, `ServletDeleteNote`, `ServletInsertJustify`, `ServletInsertNewNote`, `ServletShowJustifyDetails`, `ServletShowJustifyList`, `ServletShowNoteDetails`, `ServletShowRegister`, `ServletUpdateJustify`, `ServletUpdateRegister`
- Other requirements this code file is linked to in the gold standard (20): `SMOS27`, `SMOS28`, `SMOS29`, `SMOS30`, `SMOS31`, `SMOS32`, `SMOS33`, `SMOS34`, `SMOS35`, `SMOS36`, `SMOS37`, `SMOS38`, `SMOS39`, `SMOS40`, `SMOS41` ...
- Verification: 5 claims, share of supported claims 0.00 (kept if at least 0.2)

**Requirement text**

```text
Nome: InserisciAssenze
Attori: Personale ATA
Descrizione: Digitalizzazione del Registro, raccolta dati dal personale ATA classe per classe
Precondizioni:
• • •
L'utente deve essere loggato al sistema come personale ATA L'utente ha svolto il caso d'uso VisualizzaElencoClassiATA Selezione una classe di cui inserire i dati nel sistema
Sequenza degli eventi
Utente
Sistema
2. L'utente seleziona gli studenti assenti 3. Clicca su salva
1. Mostra all'utente una schermata con gli alunni e dei radio button per selezionare se un alunno è assente o presente. Di default l'alunno è presente.
4. Il sistema invia i dati al server. Il server per ogni assenza invia una e- mail di notifica al genitore dell'alunno.
Postcondizioni:
• I dati di assenze sono stati inseriti nel sistema, ed il sistema ha inviato le notifiche ai genitori. All'utente è mostrata di nuovo la schermata iniziale.
•	Connessione al server SMOS interrotta. •	L’utente interrompe l’operazione.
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
After analyzing the requirement and the source code, I can see that the requirement describes a functionality for inserting absences, which is a specific feature of the system. The source code, on the other hand, is a servlet that handles HTTP requests and responses, and it appears to be implementing the functionality described in the requirement.

Upon closer inspection, I can see that the servlet is handling the insertion of absences, as well as other related tasks, such as retrieving data from the database and sending notifications to parents. The code is also checking for preconditions, such as whether the user is logged in and has the necessary permissions.

Based on this analysis, I believe that there is a traceability link between the requirement and the source code. The source code is implementing the functionality described in the requirement, and the code is structured in a way that reflects the steps and preconditions outlined in the requirement.

<trace>yes</trace>
```

**Claims and checks**

1. Claim: The servlet handles HTTP requests for the 'InserisciAssenze' functionality.
   - Cited name: `ServletUpdateRegister`
   - Verdict: **unsupported**. Checker's reason: method names do not indicate handling of 'InserisciAssenze' functionality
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

3. Claim: The servlet retrieves the list of absent students from the request parameters.
   - Cited name: `pRequest.getParameterValues("absences")`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

4. Claim: The servlet updates the absence status for each student in the list.
   - Cited name: `managerRegister.insertAbsence(tmpAbsence)`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

5. Claim: The servlet sends an email notification to the parents of the absent students.
   - Cited name: `Environment.DEFAULT_ERROR_MESSAGE`
   - Verdict: **identifier-not-declared**
   - The cited name is not declared in this file, so the claim failed without a check.

---
