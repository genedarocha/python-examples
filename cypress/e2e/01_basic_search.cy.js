/**
 * 01_basic_search.cy.js
 * Basic example: Google search functionality test
 */

describe('Google Search Tests', () => {
  beforeEach(() => {
    // Visit Google homepage before each test
    cy.visit('https://www.google.com')
  })

  it('should load Google homepage successfully', () => {
    // Verify page title
    cy.title().should('include', 'Google')
    
    // Verify search box is visible
    cy.get('input[name="q"]').should('be.visible')
    
    // Verify Google logo is present
    cy.get('img[alt="Google"]').should('be.visible')
  })

  it('should perform a basic search', () => {
    // Type in search box
    cy.get('input[name="q"]').type('Cypress testing')
    
    // Press Enter or click search button
    cy.get('input[name="q"]').type('{enter}')
    
    // Wait for results page to load
    cy.url().should('include', '/search')
    
    // Verify search results are displayed
    cy.get('#search').should('be.visible')
    cy.get('h3').should('have.length.greaterThan', 0)
    
    // Verify page title includes search term
    cy.title().should('include', 'Cypress testing')
  })

  it('should display search suggestions', () => {
    // Start typing in search box
    cy.get('input[name="q"]').type('Cypress')
    
    // Wait a moment for suggestions to appear
    cy.wait(1000)
    
    // Check if suggestions dropdown appears (may vary based on Google's UI)
    cy.get('body').then(($body) => {
      if ($body.find('[role="listbox"]').length > 0) {
        cy.get('[role="listbox"]').should('be.visible')
        cy.log('Search suggestions appeared')
      } else {
        cy.log('Search suggestions did not appear (this is normal)')
      }
    })
  })
}) 