# File vault

## Given Task

- File Encryption prevents unauthorized access to files by those who physically access a computer/drive.
- This is especially important to protect lost/stolen devices' data/information against unauthorised accesses.
- For this exercise, you will be designing software (IOS patch) that protects data while sitting on systems' storage, and then adding and implementing this on your selected Operating System.
- Follow the steps below in order, as you might find it harder if you don't. 
- Complete each step beforemoving on to the next.


- [x] List the essential features that a File Encryption should have. Look at similar products for this (e.g.,macOS FileVault).
- [x] Design your software/patch to be added to your selected. This should involve communications with the existing parts of the OS.
- [x] Implement and test your code using an incremental method.
- [x] Embed your code in your selected Operating System and perform an integration test that includes designing and running an experiment to evaluate the performance of the implemented functionalities.


## Documentation

### Description

The file encryption system is designed to securely encrypt and decrypt files using the Advanced Encryption Standard (AES) algorithm. The system ensures that files can only be decrypted on the same machine where they were encrypted by leveraging the unique hardware ID of the OS. The solution features a graphical user interface (GUI) built with Tkinter, and it supports Windows operating systems for now, it could have supported the macos but the CTkMessagebox library doesnt work well in macOS systems.

### Workflow diagram
#### Encryption workflow
![encryption_workflow](documentation_assets/encryption_workflow.jpg)

#### Decryption workflow
![decryption_workflow](documentation_assets/decryption_workflow.jpg)

### Functional and Non-Functional Requirements

#### Functional Requirements

1. **File Encryption**: The system must encrypt files using the AES algorithm leveraging os level features.
2. **File Decryption**: The system must decrypt files that were encrypted by the same application on the same machine.
3. **Password**: User must be authenticated using password to perform encryption/decryption operations.
4. **Database Management**: Store file names in an SQLite database using SQLAlchemy (using this as TOC).
5. **GUI Interface**: Provide a user-friendly GUI for file encryption and decryption operations.
6. **Salt Randomization**: Implement salt randomization using PBKDF2HMAC for added security.

#### Non-Functional Requirements

1. **Performance**: The encryption and decryption processes should be optimized for performance using profiling tools like line_profiler and memory_profiler.
2. **Security**: Ensure high security standards by utilizing robust encryption algorithms and secure key management practices.
3. **Portability**: Currently, the system supports Windows OS, because CTkMessagebox library doesnt work well in macOS systems. Future iterations should consider cross-platform compatibility.
4. **Usability**: The system should be easy to use, with an intuitive interface provided by Custom Tkinter.
5. **Reliability**: The system should be reliable, ensuring that files are consistently encrypted and decrypted without data loss.

#### Security Features

1. **AES Encryption**: Uses the AES algorithm for secure file encryption.
2. **Hardware ID Integration**: Utilizes the hardware ID of the machine to create a unique hash, ensuring files can only be decrypted on the same machine.
3. **Salt Randomization**: Uses PBKDF2HMAC for generating salts, enhancing security against brute-force attacks.
4. **Database Security**: Stores file names securely in an SQLite database.
5. **Password Protected**: Ensures security for storage.

### Design of Software/Patch

#### Overview

The software design includes the following components:
- **Encryption/Decryption Engine**: Handles the core functionality of file encryption and decryption using the AES algorithm.
- **GUI Module**: Provides a graphical interface for users to interact with the application.
- **Database Module**: Manages the storage of file names and metadata using SQLAlchemy and SQLite.
- **Hardware ID Module**: Retrieves the hardware ID of the OS using platform-specific commands (ioreg for macOS and wmic for Windows).
- **Salt and Key Management**: Uses PBKDF2HMAC for generating salts and deriving encryption keys.

#### Communications with the OS

- **Hardware ID Retrieval**: The system communicates with the OS to retrieve the hardware ID, ensuring that the encryption key is tied to the specific machine.
- **File System Operations**: The system performs read and write operations on the file system to encrypt and decrypt files.

### Implementation of File Encryption

The implementation includes:
- **AES Algorithm**: The core encryption and decryption processes are implemented using the cryptography library’s AES functionality.
- **SQLite Database**: File names and metadata are stored in an SQLite database managed by SQLAlchemy.
- **Hardware ID**: The hardware ID is retrieved using platform-specific commands and combined with a salt to create a unique hash.
- **GUI**: The GUI is implemented using Tkinter, providing an interface for file selection and encryption/decryption operations.

### Testing Plan for Validating Software

#### Unit Testing

- **Encryption/Decryption**: Test the encryption and decryption functions to ensure they work correctly.
- **Database Operations**: Validate database read/write operations.
- **Hardware ID Retrieval**: Test the hardware ID retrieval process on supported platforms.
- **GUI Functionality**: Test the GUI for usability and functionality.

#### Performance Testing

- **Profiling**: Use line_profiler and memory_profiler to identify and optimize performance bottlenecks in the encryption and decryption processes.

### Integrating/Adding the Component/Patch to OS

#### Integration Steps

1. **Installation**: Provide an installer for the application that sets up the necessary environment, including Python, required libraries, and database initialization.
2. **Configuration**: Configure the application to run on startup or as a service if required.
3. **User Permissions**: Ensure the application has the necessary permissions to access the file system and retrieve hardware information.

### Integration Testing Plan

#### Design and Run Experiment

1. **Environment Setup**: Set up a controlled environment like PYenv to run the application on multiple machines.
2. **Performance Evaluation**: Measure the encryption/decryption performance and resource usage.
3. **Compatibility Testing**: Test the application on different versions of Windows to ensure compatibility.
4. **Security Testing**: Evaluate the security of the encryption keys and the effectiveness of the hardware ID-based decryption restriction.

### Possible Limitations, Failures, and Difficulties

- **Platform Dependency**: Currently limited to Windows OS.
- **Hardware ID Retrieval**: Differences in hardware ID retrieval methods across platforms may cause compatibility issues.
- **Performance Overhead**: Encryption and decryption processes may introduce performance overhead, especially for large files even though using multi-threading and multi-processing.
- **GUI Limitations**: The Tkinter-based GUI may not offer advanced features available in more modern frameworks.

### Result
#### Encryption page
![Encryption GUI](documentation_assets/encryption_gui.jpg)
#### Decryption Page
![Decryption GUI](documentation_assets/decryption_gui.jpg)
#### Alert dialog for incorrect password
![incorrect_password GUI](documentation_assets/incorrect_password.jpg)
#### Alert dialog for incomplete form
![validation_gui GUI](documentation_assets/validation_gui.jpg)
#### Dialog for successful encryption
![encrypt_success GUI](documentation_assets/encrypt_success.jpg)
#### Dialog for successful decrytion
![decrypt_success GUI](documentation_assets/decrypt_success.jpg)

### Conclusion

#### Recommendations for Extension

1. **Cross-Platform Support**: Extend the application to support other operating systems like macOS and Linux.
2. **Enhanced GUI**: Improve the GUI using a more advanced framework like PyQt or Kivy.
3. **Cloud Integration**: Explore integration with cloud storage solutions for encrypted file storage.

#### Personal Reflection

Working on this project has deepened my understanding of encryption technologies, secure key management, and the challenges of ensuring platform compatibility. Implementing hardware ID-based encryption was particularly enlightening, demonstrating the complexities of tying software functionality to hardware characteristics.

### References

## Execution
! Make sure that you are running windows 10/11 with winget capablities for seamless installation of packages.

### Setup
Open a powershell terminal as admin in the root folder of this codebase
1. Paste the below command to install pyenv
```
Invoke-WebRequest -UseBasicParsing -Uri "https://raw.githubusercontent.com/pyenv-win/pyenv-win/master/pyenv-win/install-pyenv-win.ps1" -OutFile "./install-pyenv-win.ps1"; &"./install-pyenv-win.ps1"
```
2. As instructed in .python-version file install python 3.12.4
```
pyenv install 3.12.4
pyenv local 3.12.4
```
3. Setup venv, install dependencies and run the project
```
python -m venv .venv
.venv/Scripts/activate
pip install -r requirements.txt
```
### Run
1. To run as vanilla:
```
python main.py
```
2. To measure performance (Optional):
```
kernprof -l -v main.py
```
3. To run memory profiler
```
python -m memory_profiler main.py
```