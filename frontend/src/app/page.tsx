"use client";

import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";

const API_BASE =
  process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

type AnalyticsSummary = {
  total_tasks: number;
  completed_tasks: number;
  pending_tasks: number;
};

export default function AnalyticsDashboard() {
  const [data, setData] = useState<AnalyticsSummary | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  const load = () => {
    setLoading(true);
    setError(null);
    fetch(`${API_BASE}/analytics`)
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then((json: AnalyticsSummary) => setData(json))
      .catch((e: Error) => setError(e.message))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    load();
  }, []);

  return (
    <div className="flex min-h-screen flex-col bg-white text-gray-900 dark:bg-gray-900 dark:text-gray-100">
      <header className="flex items-center justify-between border-b p-6 dark:border-gray-800">
        <h1 className="text-2xl font-bold">Task analytics</h1>
        <Button type="button" variant="outline" onClick={load} disabled={loading}>
          {loading ? "Loading…" : "Refresh"}
        </Button>
      </header>
      <main className="flex-1 p-6">
        {error && (
          <p className="mb-4 text-sm text-red-600 dark:text-red-400" role="alert">
            {error} — ensure the API is running and CORS allows this origin (
            <code className="rounded bg-gray-100 px-1 dark:bg-gray-800">NEXT_PUBLIC_API_URL</code>
            ).
          </p>
        )}
        {data && (
          <div className="grid gap-6 sm:grid-cols-3">
            <Card>
              <CardContent className="space-y-1 pt-6">
                <p className="text-sm text-gray-500 dark:text-gray-400">Total tasks</p>
                <p className="text-3xl font-semibold tabular-nums">{data.total_tasks}</p>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="space-y-1 pt-6">
                <p className="text-sm text-gray-500 dark:text-gray-400">Completed</p>
                <p className="text-3xl font-semibold tabular-nums text-emerald-600 dark:text-emerald-400">
                  {data.completed_tasks}
                </p>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="space-y-1 pt-6">
                <p className="text-sm text-gray-500 dark:text-gray-400">Pending</p>
                <p className="text-3xl font-semibold tabular-nums text-amber-600 dark:text-amber-400">
                  {data.pending_tasks}
                </p>
              </CardContent>
            </Card>
          </div>
        )}
        {!data && !error && loading && (
          <p className="text-gray-500 dark:text-gray-400">Fetching analytics…</p>
        )}
      </main>
    </div>
  );
}
