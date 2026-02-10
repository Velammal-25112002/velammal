from playwright.sync_api import Page


class DropdownSelection:
    """
    Utility class for handling dropdown selections based on label text.
    """

    def __init__(self, page: Page):
        self.page = page

    def select(self, label_text: str, option_text: str) -> None:
        dropdown = self.page.locator(
            f"//div[div[label[normalize-space()='{label_text}']]]//i"
        )
        dropdown.click()

        option = self.page.locator(
            f"//div[@role='option']//span[normalize-space()='{option_text}']"
        )
        option.wait_for(state="visible", timeout=5000)
        option.click()


class Commons:
    """
    Common reusable UI element utilities.
    """

    def __init__(self, page: Page):
        self.page = page

    def input_by_label(self, label: str):
        return self.page.locator(
            f"//div[div[label[normalize-space()='{label}']]]//input"
        )

    def input_by_placeholder(self, placeholder: str):
        return self.page.locator(f"input[placeholder='{placeholder}']")

    def button(self, name: str):
        return self.page.get_by_role("button", name=name)
