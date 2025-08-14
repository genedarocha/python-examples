/**
 * 02_form_interactions.cy.js
 * Basic example: Form interaction tests
 */

describe('Form Interaction Tests', () => {
  it('should fill and submit a test form', () => {
    // Visit a test form page
    cy.visit('https://httpbin.org/forms/post')
    
    // Fill out form fields
    cy.get('input[name="custname"]').type('John Doe')
    cy.get('input[name="custtel"]').type('555-1234')
    cy.get('input[name="custemail"]').type('john@example.com')
    
    // Select radio button
    cy.get('input[value="large"]').check()
    
    // Select from dropdown
    cy.get('select[name="size"]').select('medium')
    
    // Check checkbox
    cy.get('input[name="topping"][value="bacon"]').check()
    
    // Fill textarea
    cy.get('textarea[name="comments"]').type('This is a test comment from Cypress')
    
    // Verify form fields are filled correctly
    cy.get('input[name="custname"]').should('have.value', 'John Doe')
    cy.get('input[name="custtel"]').should('have.value', '555-1234')
    cy.get('input[name="custemail"]').should('have.value', 'john@example.com')
    cy.get('input[value="large"]').should('be.checked')
    cy.get('select[name="size"]').should('have.value', 'medium')
    cy.get('input[name="topping"][value="bacon"]').should('be.checked')
    cy.get('textarea[name="comments"]').should('contain.value', 'This is a test comment from Cypress')
    
    // Submit form (commented out to avoid actual submission)
    // cy.get('input[type="submit"]').click()
    
    cy.log('Form filled successfully!')
  })

  it('should validate form field requirements', () => {
    cy.visit('https://httpbin.org/forms/post')
    
    // Try to submit empty form
    cy.get('input[type="submit"]').click()
    
    // Check if browser validation appears (this may vary)
    cy.get('input[name="custname"]').then(($input) => {
      if ($input[0].validationMessage) {
        expect($input[0].validationMessage).to.not.be.empty
      }
    })
  })
}) 