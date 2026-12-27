import { HttpClient } from '@angular/common/http';
import { Component, computed, inject, signal } from '@angular/core';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { DatePipe, LowerCasePipe } from '@angular/common';
import { catchError, of, switchMap, timer } from 'rxjs';

interface Mesure {
  id: number;
  voiture: number;
  temperature: number;
  couleur: string;
  recueLe: string;
}

@Component({
  imports: [DatePipe, LowerCasePipe],
  selector: 'app-root',
  styleUrl: './app.css',
  templateUrl: './app.html',
})
export class App {
  private readonly http = inject(HttpClient);

  protected readonly mesures = signal<Mesure[]>([]);
  protected readonly panne = signal(false);

  // Pour chaque voiture, on garde seulement sa mesure la plus recente
  protected readonly voitures = computed(() => {
    const dernieres = new Map<number, Mesure>();
    for (const mesure of this.mesures()) {
      if (!dernieres.has(mesure.voiture)) {
        dernieres.set(mesure.voiture, mesure);
      }
    }
    return [...dernieres.values()].sort((a, b) => a.voiture - b.voiture);
  });

  constructor() {
    // Toutes les 2 secondes, on redemande les mesures
    timer(0, 2000)
      .pipe(
        switchMap(() =>
          this.http.get<Mesure[]>('/api/mesures').pipe(catchError(() => of(null))),
        ),
        takeUntilDestroyed(),
      )
      .subscribe((mesures) => {
        this.panne.set(mesures === null);
        if (mesures) {
          this.mesures.set(mesures);
        }
      });
  }
}
