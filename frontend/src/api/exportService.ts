import api from "./index.ts";


export const exportService = {
    async export(listId: string): Promise<Blob> {
        const { data } = await api.get<Blob>(`/api/lists/export-pdf/${listId}`,
            {
                responseType: 'blob'
            })
        return data
    },
}
export default exportService
