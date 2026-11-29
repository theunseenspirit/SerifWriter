import { toast } from './ui/dialogs.ts';

// New versions arrive through the service worker. The app looks every 15 minutes
// and whenever it comes back to the screen; "Check for updates" looks now and,
// if there is one, saves your writing and restarts into it.

export const APP_VERSION = typeof __APP_VERSION__ === 'string' ? __APP_VERSION__ : 'development';
const LOCAL = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);

/** What the Mac's server last reported about pulling new versions (only when served by `npm start`). */
async function serverReport(): Promise<{ ok: boolean; message: string; head: string; branch: string } | null> {
  if (!LOCAL) return null;
  try {
    const r = await fetch(`./update-status.json?t=${Date.now()}`, { cache: 'no-store' });
    return r.ok ? await r.json() : null;
  } catch { return null; }
}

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
    try { await reg.update(); } catch (e) {
      // The installed app opens from its own copy; with no server behind it there is nothing to update from.
      throw new Error(LOCAL ? 'the SerifWriter server on this Mac is not running. Start it (npm start, or npm run autostart once to keep it running), then try again.' : String((e as Error).message || e));
    }
    const w = reg.installing || reg.waiting;
    if (!w) {
      window.dispatchEvent(new CustomEvent('sw-checking', { detail: false }));
      dismiss();
      const rep = await serverReport();
      if (rep && !rep.ok) toast(`This Mac could not download the newest version (${rep.message}). You have ${APP_VERSION}.`, { kind: 'error', timeout: 0, action: 'OK' });
      else toast(`You have the latest version (${APP_VERSION}).`, { kind: 'success', timeout: 3000 });
      return;
    }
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
