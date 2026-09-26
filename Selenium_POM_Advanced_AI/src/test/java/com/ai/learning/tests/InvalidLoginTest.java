package com.ai.learning.tests;

import com.ai.learning.framework.base.BaseTest;
import com.ai.learning.pages.LoginPage;
import java.util.Locale;
import org.testng.Assert;
import org.testng.annotations.Test;

public class InvalidLoginTest extends BaseTest {

    @Test
    public void invalidCredentialsShouldDisplayValidationMessage() {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.open();
        loginPage.login("wrong_user@example.com", "wrong_password");

        Assert.assertTrue(loginPage.isErrorVisible(), "Expected an error validation message for invalid login credentials.");
        String message = loginPage.getErrorText().toLowerCase(Locale.ROOT);
        Assert.assertTrue(
                message.contains("check your username") || message.contains("incorrect") || message.contains("password"),
                "Expected the Salesforce error message to describe the invalid credentials flow."
        );
    }
}
