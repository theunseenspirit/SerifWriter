import { toast } from './ui/dialogs.ts';

// New versions arrive through the service worker. The app looks every 15 minutes
// and whenever it comes back to the screen; "Check for updates" looks now and,
// if there is one, saves your writing and restarts into it.

let registration: ServiceWorkerRegistration | null = null;
let beforeRestart: () => Promise<void> = async () => {};

export function setRegistration(reg: ServiceWorkerRegistration): void { registration = reg; }
/** Called before the app restarts into a new version (to save what is being written). */
export function onBeforeRestart(fn: () => Promise<void>): void { beforeRestart = fn; }

export async function restartInto(w: ServiceWorker): Promise<void> {
  try { await beforeRestart(); } catch { /* the journal still has it */ }
  w.postMessage('skipWaiting'); // the controllerchange handler reloads
}

/** Waits for a worker being installed to finish (or fail). */
const installed = (w: ServiceWorker) => new Promise<boolean>((resolve) => {
  if (w.state === 'installed' || w.state === 'activated') { resolve(true); return; }
  const done = () => {
    if (w.state === 'installed' || w.state === 'activated') resolve(true);
    else if (w.state === 'redundant') resolve(false);
  };
  w.addEventListener('statechange', done);
});

export async function checkForUpdates(): Promise<void> {
  const reg = registration;
  if (!reg) { toast('Updates are checked only in the installed app.', { timeout: 2600 }); return; }
  if (!navigator.onLine) { toast('You are offline — connect to check for a new version.', { kind: 'error', timeout: 3000 }); return; }
  const dismiss = toast('Checking for a new version…', { timeout: 0 });
  window.dispatchEvent(new CustomEvent('sw-checking', { detail: true }));
  try {
    await reg.update();
    const w = reg.installing || reg.waiting;
    if (!w) { window.dispatchEvent(new CustomEvent('sw-checking', { detail: false })); dismiss(); toast('You have the latest version.', { kind: 'success', timeout: 2400 }); return; }
    if (!(await installed(w))) throw new Error('the new version did not download');
    dismiss();
    toast('Updating to the new version…', { timeout: 0 });
    await restartInto(reg.waiting || w);
  } catch (e) {
    window.dispatchEvent(new CustomEvent('sw-checking', { detail: false }));
    dismiss();
    toast(`Could not check for updates: ${(e as Error).message || e}`, { kind: 'error', timeout: 4000 });
  }
}
