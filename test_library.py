import pytest
from book import EBook, PrintedBook, Book # Import Book for the isinstance check
from payment import CreditCardPayment, PayPalPayment, LibrarySystem, PaymentMethod

# --- Test 1: Polymorphism Test (LMS Requirement) ---
def test_late_fee_polymorphism():
    """
    Verifies that EBook and PrintedBook calculate late fees differently (Polymorphism).
    This ensures the calculateLateFee() method behaves according to the specific subclass.
    """
    ebook = EBook("EBook Title", "Author", 10)
    printed = PrintedBook("Printed Title", "Author", 20)
    days = 5  # Example late period

    # EBook Fee: 5 days * $0.50/day = $2.50
    assert ebook.calculateLateFee(days) == 2.5, "EBook late fee incorrect"

    # PrintedBook Fee: 5 days * $1.50/day = $7.50
    assert printed.calculateLateFee(days) == 7.5, "PrintedBook late fee incorrect"

# --- Test 2: Dependency Inversion Principle (DIP) Test (SOLID Requirement) ---
def test_dependency_inversion_check():
    """
    Verifies that the high-level LibrarySystem depends on the PaymentMethod abstraction (DIP).
    """
    # Instantiate the LibrarySystem with a concrete low-level module
    credit_system = LibrarySystem(CreditCardPayment())
    
    # ASSERTION: Check if the dependency (payment_method) is an instance of the abstract base class
    assert isinstance(credit_system.payment_method, PaymentMethod), \
        "LibrarySystem should depend on the PaymentMethod abstraction."

# --- Test 3: Encapsulation & Abstraction Test (OOP Requirement) ---
def test_book_encapsulation_and_abstraction():
    """
    Verifies that private attributes are accessed correctly via public getters/setters (Encapsulation)
    and confirms the concrete class is derived from the abstract base (Abstraction).
    """
    book = PrintedBook("Initial Title", "Author", 100)
    
    # 1. Encapsulation Check (Getters/Setters)
    book.set_title("New Title for Test")
    assert book.get_title() == "New Title for Test"

    # 2. Abstraction Check (Is it a type of Book?)
    assert isinstance(book, Book), "PrintedBook must inherit from the abstract Book class."