package com.ai.learning.tests;

import com.ai.learning.framework.base.BaseTest;
import com.ai.learning.pages.LoginPage;
import org.testng.Assert;
import org.testng.SkipException;
import org.testng.annotations.Test;

public class ValidLoginTest extends BaseTest {

    @Test
    public void validCredentialsShouldAllowNavigation() {
        String username = config.getUsername();
        String password = config.getPassword();

        if (username.isBlank() || password.isBlank()) {
            throw new SkipException(
                    "Salesforce credentials are not configured. Set SALESFORCE_USERNAME and SALESFORCE_PASSWORD or update config.properties.");
        }

        LoginPage loginPage = new LoginPage(driver);
        loginPage.open();
        loginPage.login(username, password);

        Assert.assertFalse(
                driver.getCurrentUrl().contains("login"),
                "Expected successful login to move away from the Salesforce login page."
        );
    }
}
