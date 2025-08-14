/**
 * 08_cypress_test_08.cy.js
 * Cypress Test 08: E2E testing example
 */

describe('Cypress Test 08', () => {
  it('should run test 08 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 08 completed')
  })
})
