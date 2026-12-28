import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { TestBed } from '@angular/core/testing';
import { App } from './app';

describe('App', () => {
  it('affiche la derniere mesure de chaque voiture', async () => {
    TestBed.configureTestingModule({ providers: [provideHttpClientTesting()] });
    const fixture = TestBed.createComponent(App);
    await new Promise((fini) => setTimeout(fini, 20));

    const http = TestBed.inject(HttpTestingController);
    http.expectOne('/api/risques').flush({ 1: 97 });
    http.expectOne('/api/mesures').flush([
      { id: 2, voiture: 1, temperature: 112, couleur: 'ROUGE', recueLe: '2026-12-27T18:31:03Z' },
      { id: 1, voiture: 1, temperature: 85, couleur: 'VERT', recueLe: '2026-12-27T18:31:02Z' },
    ]);
    await fixture.whenStable();

    const cartes = fixture.nativeElement.querySelectorAll('article');
    expect(cartes.length).toBe(1);
    expect(cartes[0].textContent).toContain('112');
    expect(cartes[0].textContent).toContain('97 %');
  });
});
