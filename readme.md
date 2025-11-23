Password Strength Analyzer: Project Report

Project Title: Password Strength Analyzer

Name: Anuj Pawar

Registration Number: 25BCE10292


1. Project Overview and Rationale

This project details the development of a Python command-line utility designed to provide an objective assessment of password security. The tool moves beyond simple length checks by employing a weighted scoring model that evaluates a password's complexity, uniqueness, and resistance to common attack vectors. The primary goal is to produce a quantifiable security score and deliver clear, actionable suggestions to the user for immediate improvement.

The system adheres to two main functional requirements: first, to calculate a score based on complexity and apply deductions for known flaws; second, to translate this score into a clear strength rating (Weak to Very Strong) accompanied by a list of personalized suggestions.

2. System Design and Scoring Logic

The application uses a Score-Based Risk Assessment Model contained entirely within the analyze_password function. This model has a maximum positive score of 7, calculated through positive awards and security deductions.

Positive Scoring (Complexity)

Points are awarded based on two main categories:

Length: Passwords meeting the minimum standard of 8 characters receive 1 point, while highly secure passwords of 12 or more characters receive 2 points, emphasizing the importance of length for higher entropy.

Character Diversity: Up to 4 points are awarded for including the four primary character sets: one point each for uppercase letters, lowercase letters, numbers, and special characters (punctuation).

Security Deductions (Vulnerability)

Crucially, the score is penalized for common security risks, reflecting a defensive programming approach:

A significant 2-point penalty is applied if the password matches any common dictionary word or easily guessed sequence (e.g., "password," "123456").

A 1-point penalty is applied if the password exhibits low character uniqueness (high repetition) or contains simple keyboard patterns (e.g., "qwerty," "abcd").

Strength Rating Scale

The final score is mapped directly to a rating, providing the user with an immediate assessment:

Very Strong: Score 6 - 7

Strong: Score 4 - 5

Medium: Score 2 - 3

Weak: Score less than 2

3. Implementation and Conclusion

The Python code utilizes efficient techniques, including the any() function and list comprehensions, to perform character set checks quickly. The string.punctuation module is used for standard special character identification, and checks for common patterns are performed using lowercase comparisons for case-insensitivity.

This project reinforces the value of prioritizing vulnerability assessment over basic checklist compliance. It delivers a practical, maintainable tool that provides a robust measure of digital security risk. Future enhancements could involve integrating mathematical entropy calculations and larger external dictionary files for more precise analysis.

End of Report