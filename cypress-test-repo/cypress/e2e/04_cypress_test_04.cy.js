/**
 * 04_cypress_test_04.cy.js
 * Cypress Test 04: E2E testing example
 */

describe('Cypress Test 04', () => {
  it('should run test 04 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 04 completed')
  })
})
